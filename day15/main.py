
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from day15.db import create_table
from day15.services.retriever import load_documents
from day15.routers import chat, prediction


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create SQLite table
    create_table()

    # Load documents for RAG
    load_documents()

    yield


app = FastAPI(
    title="Student AI Assistant",
    description="RAG Chatbot and ML Sentiment Prediction API",
    lifespan=lifespan
)


# Register API routers
app.include_router(chat.router)
app.include_router(prediction.router)


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "Student AI Assistant is running"
    }


# Serve frontend
STATIC_FOLDER = Path(__file__).resolve().parent / "static"

app.mount(
    "/",
    StaticFiles(directory=STATIC_FOLDER, html=True),
    name="static"
)
