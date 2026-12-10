## Day 4 – First Retrieval

### Questions Tested

1. What are the course objectives of Machine Learning?
2. What are the course outcomes?
3. Who is the CEO of Google?

### Observations

**Question 1: Course objectives of Machine Learning**
- Retrieval successfully found the Machine Learning course objectives.
- Result 2 contained the exact course objectives.
- Other results included course outcomes and unrelated syllabus content.

**Question 2: Course outcomes**
- Retrieval found relevant Machine Learning course outcomes.
- However, it also returned Computer Networks content.
- The question was too broad because the PDF contains outcomes for multiple subjects.

**Question 3: Who is the CEO of Google?**
- The PDF does not contain the answer.
- ChromaDB still returned three chunks.
- The retrieved chunks were unrelated to the question.

### Additional Observation: Repeated Headers

The repeated university header text, including "Page 5 of 56", appeared in the retrieved results. This may introduce unnecessary information into the retrieval process.

### Conclusion

The retrieval system successfully converts questions into embeddings and retrieves the three most similar document chunks using ChromaDB. However, semantic similarity does not guarantee that retrieved chunks contain the correct answer. Broad questions and questions outside the PDF's content can produce irrelevant results. These limitations will be investigated in later stages.

