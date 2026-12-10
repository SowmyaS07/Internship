
import sqlite3
from pathlib import Path


# Database file location
DB_PATH = Path(__file__).resolve().parent / "chat_history.db"


# Connect to SQLite database
def get_connection():
    return sqlite3.connect(DB_PATH)


# Create chat_messages table
def create_table():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Save user and chatbot messages
def save_message(session_id, role, content):

    connection = get_connection()

    connection.execute(
        """
        INSERT INTO chat_messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (session_id, role, content)
    )

    connection.commit()
    connection.close()


# Retrieve the latest messages
def get_last_messages(session_id, limit=10):

    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT role, content
        FROM chat_messages
        WHERE session_id = ?
        ORDER BY id DESC
        LIMIT ?
        """,
        (session_id, limit)
    )

    messages = cursor.fetchall()

    connection.close()

    messages.reverse()

    return [
        {
            "role": role,
            "content": content
        }
        for role, content in messages
    ]
