from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse

from day13.database import (
    create_table,
    save_message,
    get_last_messages
)

from day13.schemas import ChatRequest

from day13.llm_service import (
    generate_response,
    generate_stream
)


app = FastAPI(title="Day 13 AI Chatbot")


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return FileResponse(
        Path(__file__).resolve().parent / "index.html"
    )


@app.post("/chat")
def chat(request: ChatRequest):

    save_message(request.session_id, "user", request.message)

    messages = get_last_messages(request.session_id, 10)

    reply = generate_response(messages)

    save_message(request.session_id, "model", reply)

    return {
        "session_id": request.session_id,
        "reply": reply
    }


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):

    save_message(request.session_id, "user", request.message)

    messages = get_last_messages(request.session_id, 10)

    def response_generator():

        complete_reply = ""

        for chunk in generate_stream(messages):
            complete_reply += chunk
            yield chunk

        save_message(request.session_id, "model", complete_reply)

    return StreamingResponse(
        response_generator(),
        media_type="text/plain"
    )