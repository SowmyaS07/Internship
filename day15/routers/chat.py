
from fastapi import APIRouter, HTTPException

from day15.schemas import ChatRequest
from day15.db import save_message, get_history
from day15.services.retriever import retrieve_documents
from day15.services.llm import generate_answer


router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):

    try:
        # Retrieve relevant documents
        chunks = retrieve_documents(request.question)

        # Generate answer using Gemini
        answer = generate_answer(request.question, chunks)

        # Save user question
        save_message(
            request.session_id,
            "user",
            request.question
        )

        # Save assistant answer
        save_message(
            request.session_id,
            "assistant",
            answer
        )

        # Get source document names
        sources = list(set(
            chunk["source"] for chunk in chunks
        ))

        return {
            "session_id": request.session_id,
            "question": request.question,
            "answer": answer,
            "sources": sources
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.get("/history/{session_id}")
def history(session_id: str):

    messages = get_history(session_id)

    return {
        "session_id": session_id,
        "messages": messages
    }
