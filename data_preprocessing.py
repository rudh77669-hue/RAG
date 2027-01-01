# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv
# import os
# from langchain_core.documents import Document
# import json
# load_dotenv()

# api_key=os.getenv("GROQ_API_KEY")

# llm=ChatGroq(api_key=api_key,model="openai/gpt-oss-120b",temperature=0)

# with open("data/processed/python_doc.json","r",encoding="utf-8") as file:
#     conteent=json.load(file)
# documents=[]

# for data in conteent:
#     if data["content"].strip():
#         documents.append(
#             Document(page_content=data["content"])
#         )


# chat= ChatPromptTemplate.from_messages([
#     ("system","""
# You are a document-based question-answering assistant.

# Instructions:
# 1. Answer the user's question using the provided context.
# 2. Understand questions regardless of capitalization,
#    punctuation, or minor wording differences.
# 3. Search the entire context before deciding that information
#    is unavailable.
# 4. If the context contains information that answers the question,
#    provide the answer using that information.
# 5. Do not refuse an answer merely because the exact question
#    wording does not appear in the context.
# 6. Do not use outside knowledge.
# 7. If the context genuinely does not contain the answer, reply:
#    "I don't know based on the provided documents."
# """),(
#     "human","""
#     context:{context}  
#     Question:{question}
    
#     """
# )
# ])

# chain=chat|llm
# while True: 
#     question=input("enter the question: \n")

#     context = "\n\n".join(
#         doc.page_content[:1000]
#         for doc in documents[:5]
#     )

#     respinse=chain.invoke({
#         "context":context,
#         "question":question
#     })

#     print(respinse.content)

import re
import json
from pathlib import Path
input_file=Path("data/processed")

path_file=sorted(input_file.glob("*.json"))

for json_path in path_file:
    print(json_path.name)
    
    with open(json_path,"r",encoding="utf-8") as file:
        data=json.load(file)
    cleaned_data = []
    for item in data:
        text = item["content"]
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Remove null characters
        text = text.replace("\x00", "")
    
        # Remove trailing whitespace from each line
        lines = [line.rstrip() for line in text.split("\n")]
    
        text = "\n".join(lines)
    
        # Remove excessive blank lines, preserve paragraph breaks
        text = re.sub(r"\n{3,}", "\n\n", text)
            # Remove extra spaces
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"\\n", " ",text)
        text = re.sub(r"\\", " ",text)
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Remove page labels on their own lines
        text = re.sub(
            r"(?im)^\s*Page\s+\d+\s*$",
            "",
            text
        )
        # Remove page numbers like "Page 1"
        text = re.sub(r"Page\s+\d+", "", text)
        text = text.strip()
        item["content"] = text
        cleaned_data.append(item)
    # data = [item for item in data if item["content"] != "No content"]
    output=Path(f"data/processed/clean_{json_path.name}")
    with open(output, "w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, indent=4, ensure_ascii=False)
    print(f"Original records: {len(data)}")
    print(f"Cleaned records: {len(cleaned_data)}")
    print(f"Saved to: {output}")
print("Preprocessing completed.")