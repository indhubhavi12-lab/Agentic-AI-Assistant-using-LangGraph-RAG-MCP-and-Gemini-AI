import sqlite3

conn = sqlite3.connect(
    "agentic_ai.db"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY,
    task TEXT,
    response TEXT
)
""")

conn.commit()

def save_memory(task, response):

    cursor.execute(
        "INSERT INTO memory(task, response) VALUES (?, ?)",
        (task, response)
    )

    conn.commit()

    return "Saved Successfully"