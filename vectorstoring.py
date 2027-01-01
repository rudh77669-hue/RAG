from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import json
from pathlib import Path

from langchain_core.documents import Document

input_folder=Path("data/processed")

json_files=sorted(input_folder.glob("*.json"))

# print(json_files)

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
)
# document=[]
all_chunks=[]
for json_path in json_files:
    
    with open(json_path,"r",encoding="utf-8") as file:
        data=json.load(file)
    document = []
    for item in data :
        content=item.get("content","").strip()
        
        if not content:
            continue
        
        document.append(
            Document(
                page_content=item["content"],
                metadata={
                    "source": item["source"],
                    "page":item["page"],
                    "category": json_path.stem.removeprefix("clean_")
                }
            )
        )
        
    chunks=text_splitter.split_documents(document)
    all_chunks.extend(chunks)
#     print(f"The file name and thier detail below  \n{json_path.name}\n")
#     print(f"Lenthg of document:{len(document)}\n")
#     print(f"Lenthg of chunks:{len(chunks)}\n")
#     print(f"chunkdetail:{chunks[0]}\n")
#     print(f"chunkdetail:{chunks[1]}\n")
#     print("="*50)
# print(f"Total chunks:{len(all_chunks)}\n")
# print(f"Chunk 0 details:{all_chunks[0]}\n")
# print(f"Chunk 179 details:{all_chunks[178]}\n")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
vector_db=FAISS.from_documents(
    documents=all_chunks,
    embedding=embeddings,
    persist_directory="database/vectorstore"
)

print("-"*50)
print("store doen ")