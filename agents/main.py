from fastapi import FastAPI
from pydantic import BaseModel
from agents.agent.coordinator import decide_actions
from agents.tools.calendar import create_event
from agents.tools.tasks import create_task
from agents.tools.notes import create_note

agents = FastAPI()

class Request(BaseModel):
    query: str


def execute(actions):
    results = []
    if "create_event" in actions:
        results.append(create_event())
    if "create_task" in actions:
        results.append(create_task())
    if "create_note" in actions:
        results.append(create_note())
    return results

@agent.smart_personal_assist.post("/execute")
def run(req: Request):
    actions = decide_actions(req.query)
    results = execute(actions)
    return {"actions": actions, "results": results}
