
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "chat_history.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_message(session_id, role, content):
    connection = get_connection()

    connection.execute(
        """
        INSERT INTO chat_history (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (session_id, role, content)
    )

    connection.commit()
    connection.close()


def get_history(session_id):
    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT role, content, created_at
        FROM chat_history
        WHERE session_id = ?
        ORDER BY id ASC
        """,
        (session_id,)
    )

    messages = cursor.fetchall()
    connection.close()

    return [
        {
            "role": row[0],
            "content": row[1],
            "created_at": row[2]
        }
        for row in messages
    ]
next