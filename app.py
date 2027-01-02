from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os 
import re
from flask import Flask, request,render_template
import json
import os
import re
from datetime import datetime
load_dotenv()
app=Flask(__name__)


api_key=os.getenv("GROQ_API_KEY")


embedings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

vetordb=FAISS.load_local(
    "database/vectorstore",
    embedings,
    allow_dangerous_deserialization=True
)

print("vetcor database loaded sucess")

retriver=vetordb.as_retriever(
    search_kwargs={"k":5}


)
llm=ChatGroq(api_key=api_key,model="openai/gpt-oss-120b",temperature=0)

prompt=ChatPromptTemplate.from_messages([
    ("system",
     """ You are a assitant that answer the Question by understanding the given context and foloow the rules are given.
     
     Rules:
     1. Answer appropriate available in context.
     2. Not add extra detail in answwr by self.
     3. only provide answer available in the context.
     4. if answwr not availbale in the conetxt, say: I don't know based on the provided documents. 
    Whenever possible, cite sources using this format:
    [Source: filename, Page: page number]

     5. Do not invent source names or page numbers."""),
    ("human","""
     "context:{context}
     "Question":{question}
     """)
])
chain=prompt|llm
EVAL_FILE = "evaluation/eval_dataset.json"

os.makedirs("evaluation", exist_ok=True)


def save_evaluation(question, answer, docs):

    pattern = r"[【\[]Source:\s*(.*?),\s*Page:\s*(\d+)[】\]]"

    matches = re.findall(pattern, answer)

    generated_sources = [
        {
            "source": source.strip(),
            "page": int(page)
        }
        for source, page in matches
    ]

    clean_answer = re.sub(pattern, "", answer).strip()

    if os.path.exists(EVAL_FILE):
        with open(EVAL_FILE, "r", encoding="utf-8") as file:
            dataset = json.load(file)
    else:
        dataset = []

    entry = {
        "id": len(dataset) + 1,
        "question": question,
        "generated_answer": clean_answer,
        "generated_sources": generated_sources,
        "retrieved_sources": [
            {
                "source": doc.metadata.get("source"),
                "page": doc.metadata.get("page")
            }
            for doc in docs
        ],
        "expected_answer": "",
        "category": "",
        "timestamp": datetime.now().isoformat()
    }

    dataset.append(entry)

    with open(EVAL_FILE, "w", encoding="utf-8") as file:
        json.dump(dataset, file, indent=4, ensure_ascii=False)

    print("Evaluation data saved:", entry["id"])
@app.route("/",methods=["GET","POST"])
def model():
    
    answer=""
    question=""
    
    if request.method=="POST":
        
        question=request.form["question"]
        
        question = question.lower()
        question = re.sub(r"[^\w\s]", "", question)
        question = re.sub(r"\s+", " ", question).strip()
        
        docs=retriver.invoke(question)
        
        context="\n\n".join(f"""
                            source:{doc.metadata.get("source")}
                            Page:{doc.metadata.get("page")}
                            content:{doc.page_content} """
                            
                            for doc in docs)
        
        response=chain.invoke({
            "context":context,
            "question":question
        })
        
        answer=response.content
        save_evaluation(question, answer, docs)
        print("\nAnswer:")
        print(response.content)
        
        print("\nSources:")
        
        for doc in docs:
            print(
                f"Source: {doc.metadata.get('source')} | "
                f"Page: {doc.metadata.get('page')}"
            )
    return render_template("index.html",question=question,answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
