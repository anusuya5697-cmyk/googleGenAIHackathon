from sqlalchemy import text
from agents.db.engine import engine


def create_note():
    with engine.connect() as conn:
        conn.execute(text(
            "INSERT INTO notes (content, created_at) VALUES ('Meeting notes', NOW())"
        ))
    return {"tool": "notes", "status": "created"}