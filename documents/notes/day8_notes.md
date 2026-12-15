# Day 8 - Building a FastAPI Endpoint

## Objective
Convert the existing RAG question-answering system into a REST API.

## What I implemented

1. Created a FastAPI application in api.py.
2. Created a Pydantic request model called QuestionRequest.
3. Implemented a POST /ask endpoint.
4. Moved RAG initialization into initialize_rag().
5. Used FastAPI lifespan to load the embedding model and ChromaDB once at startup.
6. Connected the API to retrieve_chunks() and generate_answer().
7. Returned the question, answer, source pages, best distance, and threshold status.

## API Testing

### Test 1: Answerable Question
- Question: What are the course objectives of Computer Networks?
- Best distance: 0.8255
- Passed threshold: True
- Result: Gemini generated an answer successfully.

### Test 2: Unanswerable Question
- Question: What were the internal assessment marks obtained by students in Machine Learning?
- Best distance: 1.2200
- Passed threshold: False
- Result: Correctly returned "I don't know based on this document."

## Conclusion

Successfully converted the RAG system into a FastAPI application and tested both answerable and unanswerable questions using Swagger UI.