
from fastapi import APIRouter, Depends
import sqlite3

from day7.database import get_db
from day7.schemas import MessageIn, MessageOut

router = APIRouter()


# POST - Store a chat message
@router.post("/", status_code=201)
def add_message(
    data: MessageIn,
    conn: sqlite3.Connection = Depends(get_db)
):
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO messages (session_id, message) VALUES (?, ?)",
        (data.session_id, data.message)
    )

    conn.commit()

    return {"message": "Chat message saved successfully"}


# GET - Retrieve messages for a session
@router.get("/{session_id}", response_model=list[MessageOut])
def get_messages(
    session_id: str,
    conn: sqlite3.Connection = Depends(get_db)
):
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM messages WHERE session_id = ?",
        (session_id,)
    )

    messages = cursor.fetchall()

    return [dict(message) for message in messages]
