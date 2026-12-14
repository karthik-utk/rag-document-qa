## Held-Out Evaluation and Gemini Answer Quality Review

### Held-Out Evaluation

- Distance threshold: 0.95 (kept fixed).
- Initial result: 8/8 correct (100%).
- After correcting the OOAD question label: 7/8 correct (87.5%).

The OOAD course outcomes were not provided in the syllabus, so the question should have been labelled unanswerable.

### Gemini Answer Quality Review

1. **Network Layer:** Answer was incomplete. Several topics, including IPv4, IPv6, IP addressing and transition mechanisms, were missing.
2. **Software Engineering:** Answer was supported by the syllabus.
3. **Automata Theory:** Answer was supported by the syllabus.
4. **OOAD:** Gemini correctly responded that it did not know based on the document.
5. **Compiler Design:** Answer was supported by the syllabus.

No clearly unsupported factual claims were identified in these five answers.

### Important Observation

The retrieval threshold only decides whether retrieved content is sufficiently close to the question. It does not guarantee that Gemini produces a complete or correct answer.

### Errors in the Original 16-Question Evaluation

**1. False Negative — Answerable question rejected**

- Question: What are the five units included in the Machine Learning syllabus?
- Expected: Answerable (True)
- Predicted: Unanswerable (False)
- Best distance: 1.125771164894104

The distance exceeded the threshold, so a valid question was rejected.

**2. False Positive — Unanswerable question accepted**

- Question: Write a Python program to implement the K-Nearest Neighbor classification algorithm with a sample dataset.
- Expected: Unanswerable (False)
- Predicted: Answerable (True)
- Best distance: 0.8702080249786377

The distance was below the threshold, so an unanswerable question passed the retrieval gate.

### Interactive Question-Answering Loop

The program continuously accepts questions from the user until they type `quit`.

For each question:

1. It generates a question embedding.
2. It retrieves the three most relevant chunks from ChromaDB.
3. It checks the best distance against the threshold of 0.95.
4. If the distance is within the threshold, Gemini generates an answer using the retrieved context.
5. If the distance exceeds the threshold, the program prints:

`Best distance: [distance]`

`I don't know based on this document`

The program then skips Gemini generation and waits for the next question.

Typing `quit` terminates the program and prints `Goodbye!`.