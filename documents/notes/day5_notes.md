## Day 5 – Improving Retrieval

### 1. Distance Scores

Printed distance scores for all three retrieved chunks across the three questions.

- Machine Learning objectives: 0.818–1.083 before cleaning and 1.029–1.180 after cleaning.
- Course outcomes: 1.069–1.279 before cleaning and 1.310–1.425 after cleaning.
- Google CEO: 1.484–1.780 before cleaning and 1.780–1.816 after cleaning.

**Observations:**

1. Relevant questions generally produced lower distances than the unrelated Google CEO question.
2. A distance threshold could help reject irrelevant results, but it needs testing before selecting a suitable value.

### 2. Header Cleaning

Removed repeated university header text and printed page numbers from each page before splitting the document.

### 3. Updated Embeddings

- Previous embeddings: 33
- New embeddings: 29
- Embedding dimensions: 384

### 4. Retrieval After Cleaning

- Machine Learning objectives: The first result contains the correct course objectives.
- Course outcomes: Results include Computer Networks and Machine Learning content.
- Google CEO: Results remain unrelated to the question.

### 5. Conclusion

Removing repeated university headers reduced the number of chunks from 33 to 29. The university name, address and printed page numbers no longer appear in the retrieved results. Retrieval still has limitations, especially when questions are broad or outside the document's content. The distance scores also changed because the cleaned text produced different chunks and embeddings.