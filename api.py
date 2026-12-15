from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel

from rag_pipeline import (
    initialize_rag,
    retrieve_chunks,
    generate_answer
)

@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_rag()

    yield


app = FastAPI(
    title="Syllabus RAG Assistant",
    description="A document-based question-answering API",
    version="1.0.0",
    lifespan=lifespan
)

class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question

    context, metadatas, best_distance, passed_threshold = retrieve_chunks(question)

    if not passed_threshold:
        return {
            "question": question,
            "answer": "I don't know based on this document.",
            "source_pages": [],
            "best_distance": best_distance,
            "passed_threshold": False
        }

    answer = generate_answer(question, context)

    source_pages = sorted(
        set(item["page"] + 1 for item in metadatas)
    )

    return {
        "question": question,
        "answer": answer,
        "source_pages": source_pages,
        "best_distance": best_distance,
        "passed_threshold": True
    }