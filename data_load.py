# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_chroma import Chroma
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# # from langchain_community import Chroma
# from langchain_community.vectorstores import Chroma 
from langchain_community.document_loaders import PyMuPDFLoader
import json
# loader1=PyMuPDFLoader("C:/Users/rudh7/Downloads/Urspcy_RAG/data/documents/python/01_python_fundamentals.pdf")

from pathlib import Path
# for doc in documnent1:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break

all_pdf_data=[]
# input_file=Path("data/documents/python")

input_file=Path("data/documents/deep_learning")
output=Path("data/processed/deep_learning.json")

pdf_files=sorted(input_file.glob("*.pdf"))

for pdf_path in pdf_files:
    print(pdf_path.name)
    loader=PyMuPDFLoader(str(pdf_path))
    document=loader.load()
    for doc in document:
        page_num=doc.metadata.get("page")
        all_pdf_data.append(
            {
                "source":pdf_path.name,
                "page":page_num + 1 if page_num is not None else None,
                "content": doc.page_content if doc.page_content.strip() else "no content"
            }
        )
with open(output,"w",encoding="utf-8") as file:
    json.dump(all_pdf_data,file,indent=4,ensure_ascii=False)
    print("\nExtraction completed!")
print(f"PDF files processed: {len(pdf_files)}")
# data=[]
# for page_num,page in enumerate(documnent1,start=1):
#     data.append({"page":page_num,"content":page.page_content if page.page_content.strip() else "no content"})
# with open("")
# for doc in documnent2:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent3:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent4:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent5:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent6:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent7:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent8:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent9:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent10:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent11:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent12:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent13:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent14:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent15:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent16:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent17:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent18:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent19:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent20:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent21:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent22:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent23:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent24:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break
# for doc in documnent25:
#     print("Page:", doc.metadata.get("page"))
#     print(doc.page_content)
#     if doc.metadata.get("page")==0:
#         break


"""nslcnoisn"""

