# RAG Evaluation Results

This file contains the evaluation results for the RAG Answer Quality Lab.

The system is evaluated using two metrics: Retrieval Hit@5 and Answer Faithfulness.

## 1. Retrieval Hit@5

Retrieval Hit@5 checks whether at least one expected relevant source document is present among the five retrieved results.

| Metric                | Result |
|-----------------------|-------:|
| Total questions       | 30     |
| Evaluated questions   | 29     |
| Successful retrievals | 28     |
| Failed retrievals     | 1      |
| Retrieval Hit@5       | 96.55% |

One question was excluded because its relevant source labels were missing.

## 2. Answer Faithfulness

Faithfulness measures whether factual claims in generated answers are supported by the retrieved context.

The evaluation uses an LLM-as-a-judge approach.

**Formula:**

Faithfulness = (Supported Claims / Total Claims) × 100

**Final results**
|Metric                    |           Result |
|--------------------------|----------------- |
|Total question            |             30   |
|Evaluated question        |             30   |
|Total claims              |             182  | 
|supported claims          |             155  | 
|Unsupported claims        |             27   |
|--------------------------|------------------| 
| Overall Faithfulness     |           85.16% | 


## 3. Final Evaluation Summary

|Evaluation Metric     |     Final Result |
|----------------------|------------------|
|Retrieval Hit@5       |         96.55%   |
|                      |                  |
|Answer Faithfulness   |         85.16%   |

