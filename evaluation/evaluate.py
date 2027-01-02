from pathlib import Path
import json
DATASET_PATH = Path("evaluation/eval_dataset.json")
RESULT_PATH = Path("evaluation/evaluation_results.json")


import os

def normalize_source(source):
    return os.path.basename(source).strip().lower()


def evaluate_retrieval(record):

    relevant_sources = {
        normalize_source(source)
        for source in record.get("relevant_sources", [])
    }

    retrieved_sources = {
        normalize_source(item["source"])
        for item in record.get("retrieved_sources", [])
        if item.get("source")
    }

    if not relevant_sources:
        return None

    return bool(relevant_sources.intersection(retrieved_sources))

def main():
    with open(DATASET_PATH,"r",encoding="utf-8") as file:
        dataset=json.load(file)
    results=[]
    hits=0
    evaluated=0

    for record in dataset:
        hit = evaluate_retrieval(record)

        results.append({
            "id":record["id"],
            "question":record["question"],
            "retrieval_hit":hit
        })
        
        if hit is not None:
            evaluated += 1

            if hit :
                hits +=1
    
    hit_rate = (hits/evaluated) * 100 if evaluated else 0

    output = {
        "total_questions": len(dataset),
        "evaluated_questions": evaluated,
        "successful_retrievals": hits,
        "failed_retrievals": evaluated - hits,
        "retrieval_hit_at_5": round(hit_rate, 2),
        "individual_results": results
    }
    
    with RESULT_PATH.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, ensure_ascii=False)

    print("\n===== RETRIEVAL EVALUATION =====")
    print("Total questions:", len(dataset))
    print("Evaluated questions:", evaluated)
    print("Successful retrievals:", hits)
    print("Failed retrievals:", evaluated - hits)
    print("Retrieval Hit@5:", round(hit_rate, 2), "%")

    print("\nResults saved to:", RESULT_PATH)


if __name__ == "__main__":
    main()
