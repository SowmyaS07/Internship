
from fastapi import APIRouter, HTTPException
from day6.schemas import ChatRequest, ChatResponse

router = APIRouter()

# In-memory session storage
sessions = {}


# POST Chat API
@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id = request.session_id

    if session_id not in sessions:
        sessions[session_id] = []

    sessions[session_id].append({
        "role": "user",
        "content": request.message
    })

    reply = "You said: " + request.message

    sessions[session_id].append({
        "role": "bot",
        "content": reply
    })

    return {
        "reply": reply,
        "history": sessions[session_id]
    }


# GET Chat History
@router.get("/history/{session_id}")
def get_history(session_id: str):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return {"history": sessions[session_id]}


# DELETE Chat History
@router.delete("/history/{session_id}")
def delete_history(session_id: str):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    del sessions[session_id]

    return {"message": "Chat history deleted successfully"}
