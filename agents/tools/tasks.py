from sqlalchemy import text
from agents.db.engine import engine


def create_task():
    with engine.connect() as conn:
        conn.execute(text(
            "INSERT INTO tasks (task, deadline) VALUES ('Prepare slides', CURRENT_DATE)"
        ))
    return {"tool": "task", "status": "created"}