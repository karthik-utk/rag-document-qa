def answer_question(question):

    context, metadata, best_distance, passed_threshold = retrieve_chunks(question)

    if not passed_threshold:
        return

    answer = generate_answer(question, context)

    print("\nGemini Answer:")
    print(answer)

def evaluate_retrieval():

    correct = 0
    total = len(test_questions)

    for item in test_questions:

        question = item["question"]
        expected = item["answerable"]

        question_embedding = embedding_model.encode([question])

        results = collection.query(
            query_embeddings=question_embedding.tolist(),
            n_results=3
        )

        best_distance = results["distances"][0][0]

        predicted = best_distance <= DISTANCE_THRESHOLD

        if predicted == expected:
            correct += 1

        print("\nQuestion:", question)
        print("Expected:", expected)
        print("Predicted:", predicted)
        print("Best distance:", best_distance)

    print("\nCorrect:", correct, "/", total)
    print("Incorrect:", total - correct, "/", total)
    print("Accuracy:", round(correct / total * 100, 2), "%")

def evaluate_heldout():

    correct = 0
    total = len(heldout_questions)

    for item in heldout_questions:

        question = item["question"]
        expected = item["answerable"]

        question_embedding = embedding_model.encode([question])

        results = collection.query(
            query_embeddings=question_embedding.tolist(),
            n_results=3
        )

        best_distance = results["distances"][0][0]

        predicted = best_distance <= 0.95

        if predicted == expected:
            correct += 1

        print("\nQuestion:", question)
        print("Expected:", expected)
        print("Predicted:", predicted)
        print("Best distance:", best_distance)

    print("\nHeld-out results:")
    print("Correct:", correct, "/", total)
    print("Incorrect:", total - correct, "/", total)
    print("Accuracy:", round(correct / total * 100, 2), "%")

if __name__ == "__main__":
    print("\nWelcome to Syllabus RAG Assistant!")

    while True:
        question = input("\nAsk your question (type 'quit' to exit): ")

        if question.lower() == "quit":
            print("Goodbye!")
            break

        answer_question(question)
