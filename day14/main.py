
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from day14.schemas import ChatRequest, SentimentRequest
from day14.rag_service import (
    load_knowledge_base,
    answer_question
)
from day14.ml_service import predict_sentiment


knowledge_base_error = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global knowledge_base_error

    try:
        load_knowledge_base()
        knowledge_base_error = None
    except Exception as error:
        knowledge_base_error = str(error)
        print("Knowledge base error:", error)

    yield


app = FastAPI(
    title="Day 14 - RAG Document Q&A Chatbot",
    lifespan=lifespan
)


@app.get("/")
def home():
    return FileResponse(
        Path(__file__).resolve().parent / "index.html"
    )


@app.get("/health")
def health():
    return {
        "status": "running",
        "documents_loaded": knowledge_base_error is None,
        "error": knowledge_base_error
    }


@app.post("/chat")
def chat(request: ChatRequest):
    if knowledge_base_error:
        raise HTTPException(
            status_code=503,
            detail=knowledge_base_error
        )

    try:
        result = answer_question(request.question)
        return result

    except Exception as error:
        print("RAG error:", error)

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question."
        )


@app.post("/sentiment")
def sentiment(request: SentimentRequest):
    prediction = predict_sentiment(request.text)

    return {
        "text": request.text,
        "sentiment": prediction
    }
