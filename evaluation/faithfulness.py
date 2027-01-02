
import json
import os
from pathlib import Path

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()


DATASET_FILE = Path("evaluation/eval_dataset.json")
RESULT_FILE = Path("evaluation/faithfulness_results.json")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)


vectordb = FAISS.load_local(
    "database/vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)


retriever = vectordb.as_retriever(
    search_kwargs={"k": 5}
)


llm = ChatGroq(
    api_key=api_key,
    model="openai/gpt-oss-120b",
    temperature=0
)



evaluation_prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a strict RAG faithfulness evaluator.

Evaluate whether the generated answer is supported by
the retrieved context.

Rules:
1. Evaluate factual claims only.
2. Do not use external knowledge.
3. A claim is supported only when the context provides evidence.
4. A claim contradicting the context is unsupported.
5. If evidence is insufficient, mark the claim unsupported.
6. Do not penalize an answer for omitting information.
7. Split the answer into individual factual claims.

Return ONLY valid JSON with these keys:
- total_claims
- supported_claims
- unsupported_claims
- faithfulness_score
- claims

Each item in claims must contain:
- claim
- supported (true or false)
- reason

Calculate the score as:
(supported_claims / total_claims) * 100

If there are no factual claims, return a score of 0.
"""),
    ("human", """
Retrieved Context:
{context}

Generated Answer:
{answer}
""")
])


evaluation_chain = evaluation_prompt | llm


def evaluate_answer(record):

    question = record["question"]
    answer = record["generated_answer"]

   
    docs = retriever.invoke(question)

    context = "\n\n".join(
        f"""
        Source: {doc.metadata.get('source')}
        Page: {doc.metadata.get('page')}
        Content: {doc.page_content}
        """
        for doc in docs
    )

    response = evaluation_chain.invoke({
        "context": context,
        "answer": answer
    })

    result_text = response.content.strip()

    
    if result_text.startswith("```"):
        result_text = result_text.split("\n", 1)[1]
        result_text = result_text.rsplit("```", 1)[0]

    result = json.loads(result_text)

    return {
        "id": record["id"],
        "question": question,
        "total_claims": result["total_claims"],
        "supported_claims": result["supported_claims"],
        "unsupported_claims": result["unsupported_claims"],
        "faithfulness_score": result["faithfulness_score"],
        "claims": result["claims"]
    }



def main():

    with open(DATASET_FILE, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    
    if RESULT_FILE.exists():
        with open(RESULT_FILE, "r", encoding="utf-8") as file:
            previous_data = json.load(file)

        results = previous_data.get("individual_results", [])
    else:
        results = []

    
    completed_ids = {item["id"] for item in results}

    for record in dataset:

        if record["id"] in completed_ids:
            print(f"Skipping question {record['id']} (already evaluated)")
            continue

        print(f"Evaluating question {record['id']}...")

        try:
            result = evaluate_answer(record)
            results.append(result)

            print(
                "Faithfulness:",
                result["faithfulness_score"],
                "%"
            )

           
            total_claims = sum(item["total_claims"] for item in results)
            supported_claims = sum(item["supported_claims"] for item in results)

            overall_score = (
                supported_claims / total_claims * 100
                if total_claims else 0
            )

            output = {
                "total_questions": len(dataset),
                "evaluated_questions": len(results),
                "total_claims": total_claims,
                "supported_claims": supported_claims,
                "unsupported_claims": total_claims - supported_claims,
                "overall_faithfulness": round(overall_score, 2),
                "individual_results": results
            }

            with open(RESULT_FILE, "w", encoding="utf-8") as file:
                json.dump(output, file, indent=4, ensure_ascii=False)

            print("Progress saved:", len(results), "/", len(dataset))

        except Exception as error:
            print(f"\nEvaluation stopped at question {record['id']}.")
            print("Reason:", error)
            print("Previously completed results are saved.")
            return

    print("\n===== FAITHFULNESS EVALUATION =====")
    print("Total questions:", len(dataset))
    print("Evaluated questions:", len(results))
    print("Total claims:", sum(item["total_claims"] for item in results))
    print("Supported claims:", sum(item["supported_claims"] for item in results))
    print("Unsupported claims:", sum(item["unsupported_claims"] for item in results))

    total_claims = sum(item["total_claims"] for item in results)
    supported_claims = sum(item["supported_claims"] for item in results)

    overall_score = (
        supported_claims / total_claims * 100
        if total_claims else 0
    )

    print("Overall Faithfulness:", round(overall_score, 2), "%")
    print("\nResults saved:", RESULT_FILE)


if __name__ == "__main__":
    main()



