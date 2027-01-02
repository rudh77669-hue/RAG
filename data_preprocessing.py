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

        
        text = text.replace("\x00", "")
    
        
        lines = [line.rstrip() for line in text.split("\n")]
    
        text = "\n".join(lines)
    
        
        text = re.sub(r"\n{3,}", "\n\n", text)
            
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"\\n", " ",text)
        text = re.sub(r"\\", " ",text)
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        
        text = re.sub(
            r"(?im)^\s*Page\s+\d+\s*$",
            "",
            text
        )
       
        text = re.sub(r"Page\s+\d+", "", text)
        text = text.strip()
        item["content"] = text
        cleaned_data.append(item)

    output=Path(f"data/processed/clean_{json_path.name}")
    with open(output, "w", encoding="utf-8") as f:
        json.dump(cleaned_data, f, indent=4, ensure_ascii=False)
    print(f"Original records: {len(data)}")
    print(f"Cleaned records: {len(cleaned_data)}")
    print(f"Saved to: {output}")
    
print("Preprocesing completed.")