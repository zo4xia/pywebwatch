import sqlite3
import os

class StateStorage:
    def __init__(self, db_path="states.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS states (
                    name TEXT PRIMARY KEY,
                    content TEXT,
                    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def get_state(self, name):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT content FROM states WHERE name = ?", (name,))
            row = cursor.fetchone()
            return row[0] if row else None

    def save_state(self, name, content):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO states (name, content, updated_at)
                VALUES (?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(name) DO UPDATE SET
                    content = excluded.content,
                    updated_at = CURRENT_TIMESTAMP
            """, (name, content))
