# Day 6 – RAG Evaluation and Gemini Integration

## What I implemented
- Created a test set containing 16 questions (8 answerable and 8 unanswerable).
- Evaluated retrieval using ChromaDB distance scores.
- Implemented a distance threshold to reject irrelevant questions.
- Integrated Gemini to generate answers using retrieved document context.
- Added source page references to the generated answers.
- Built an interactive question-answering loop.

## What I measured

Threshold	Correct	Incorrect	Accuracy
0.95	14/16	2/16	87.5%
1.05	12/16	4/16	75%
1.10	12/16	4/16	75%

## Selected threshold
I selected 0.95 as my preliminary distance threshold based on this test set.

The evaluation is limited to 16 questions, so further testing is needed.

## What I learned
- Retrieval distance helps identify potentially relevant documents.
- A threshold can filter questions that are unlikely to be answered from the document.
- Gemini generates answers using retrieved context.
- Source page references improve answer traceability.
