from langchain_community.document_loaders import PyMuPDFLoader
import json
from pathlib import Path


all_pdf_data=[]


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
