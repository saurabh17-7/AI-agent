import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).with_name("chat_history.db")


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(role, content):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(
            "INSERT INTO messages (role, content) VALUES (?, ?)",
            (role, content)
        )


def load_messages():
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute(
            "SELECT role, content FROM messages ORDER BY id"
        ).fetchall()

    return [
        {"role": row[0], "content": row[1]}
        for row in rows
    ]


def clear_messages():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DELETE FROM messages")


if __name__ == "__main__":
    init_db()
    print("Database created successfully!")