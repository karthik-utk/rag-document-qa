import re
import os
import chromadb
from google import genai
from dotenv import load_dotenv
from test_questions import test_questions
from heldout_questions import heldout_questions

from sentence_transformers import SentenceTransformer
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DISTANCE_THRESHOLD = 0.95

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
gemini_client = genai.Client(api_key=API_KEY)
MODEL_NAME = "gemini-3.5-flash-lite"

pdf_path = "documents/Syllabus.pdf"
loader = PyPDFLoader(pdf_path)
pages = loader.load()

for page in pages:
    page.page_content = re.sub(
        r"JAWAHARLAL NEHRU TECHNOLOGICAL UNIVERSITY KAKINADA.*?Page \d+ of \d+",
        "",
        page.page_content,
        flags=re.DOTALL
    )

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 800,
    chunk_overlap = 100
)

chunks = text_splitter.split_documents(pages)

chroma_client = chromadb.Client()

collection = chroma_client.create_collection(
    name="syllabus_collection"
)

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [chunk.page_content for chunk in chunks]
embeddings = embedding_model.encode(texts)

collection.add(
    ids=[str(i) for i in range(len(chunks))],
    documents=[chunk.page_content for chunk in chunks],
    embeddings=embeddings.tolist(),
    metadatas=[chunk.metadata for chunk in chunks]
)

def retrieve_chunks(question):

    question_embedding = embedding_model.encode([question])

    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=3
    )

    best_distance = results["distances"][0][0]
    print("Best distance:", best_distance)
    
    if best_distance > DISTANCE_THRESHOLD:
        print("I don't know based on this document")
        return None, None

    context = "\n\n".join(
        f"[Source Page {metadata['page'] + 1}]\n{document}"
        for document, metadata in zip(
            results["documents"][0],
            results["metadatas"][0]
        )
    )
    return context, results["metadatas"][0]

def generate_answer(question, context):

    prompt = f"""
    You are a document-based question-answering assistant.

    Rules:
    1. Answer using ONLY the provided context.
    2. Do not use outside knowledge.
    3. If the answer is missing or insufficient, say:
       "I don't know based on this document."
    4. Mention the source page number(s) for your answer.
    5. Never invent information or page numbers.

    Context:
    {context}

    Question:
    {question}
    """

    try:
        response = gemini_client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text
    except Exception as e:
        print("Gemini API error:", e)
        return "Unable to generate an answer right now. Please try again later."


def answer_question(question):

    context, metadata = retrieve_chunks(question)

    if context is None:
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
