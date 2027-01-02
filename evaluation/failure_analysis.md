# Failure Analysis – RAG Answer Quality Lab

## 1. Overview

The RAG Answer Quality Lab was evaluated using 30 questions across 25 PDF documents. The evaluation focused on retrieval quality, answer faithfulness, data processing, and system reliability.

## 2. Evaluation Results

| Metric                            | Result |
|-----------------------------------|-------:|
| Retrieval Hit@5                   | 96.55% |
| Questions evaluated for retrieval | 29     |
| Answer Faithfulness               | 85.16% |
| Total factual claims              | 182    |
| Supported claims                  | 155    |
| Unsupported claims                | 27     |

## 3. What Failed and Why

**1. Retrieval failure:** One of the 29 evaluable questions did not retrieve its expected relevant source document within the top five results. This may be caused by differences between question wording and document content or limitations in semantic similarity ranking.

**2. Unsupported answer claims:** Out of 182 factual claims, 27 were marked unsupported. This may happen when retrieved context is incomplete, relevant information is missing from the selected chunks, or the language model generates additional details without sufficient evidence.

**3. API failures and rate limits:** During evaluation, the Groq API returned a rate-limit error because the daily request limit was reached. This interrupted evaluation before all questions could be processed. The evaluation script was improved to save results after each successful question and resume from previously completed questions. This prevented completed evaluation results from being lost.

**4. Potential PDF and data-loading issues:** PDF processing can fail when files are corrupted, password-protected, empty, or contain scanned pages without extractable text. Incorrect file paths or missing documents can also interrupt document loading. These situations require file validation and appropriate error handling.

**5. Potential vector database loading issues:** The FAISS vector database depends on the stored index and compatible embedding configuration. Missing index files, incorrect paths, or incompatible embedding models can prevent the vector database from loading correctly.

**6. Evaluation and JSON parsing failures:** The faithfulness evaluator expects valid JSON from the language model. Unexpected formatting, incomplete responses, or API errors can cause parsing or evaluation failures. Saving results incrementally and handling exceptions helps reduce the impact.

**7. Missing relevance labels:** One question was excluded from Retrieval Hit@5 because its relevant source labels were missing. This reduced the retrieval evaluation denominator from 30 to 29 questions.

## 4. Possible Improvements

- Experiment with different chunk sizes and overlap values.
- Introduce hybrid search or reranking to improve retrieval.
- Validate PDF files before processing and handle unreadable documents.
- Add better error handling for PDF extraction and vector database loading.
- Implement API retry logic with appropriate delays for temporary rate limits.
- Strengthen prompts to reduce unsupported claims.
- Validate and recover malformed JSON responses.
- Review unsupported claims manually.
- Complete missing relevance labels in the evaluation dataset.

## 5. Conclusion

The system achieved 96.55% Retrieval Hit@5 and 85.16% answer faithfulness. Although retrieval performed well overall, unsupported claims and API limitations highlighted areas for improvement. Incremental result saving improved evaluation reliability, while better data validation, API error handling, and retrieval strategies could make the system more robust.