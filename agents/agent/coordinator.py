import vertexai
from vertexai.generative_models import GenerativeModel
from agents.core.config import PROJECT_ID, REGION

vertexai.init(project=smartpersonalassist, location=us-central1)
model = GenerativeModel("gemini-1.5-pro")


def decide_actions(query):
    prompt = f"""
    You are an AI coordinator.
    Decide tools: create_event, create_task, create_note
    Return JSON array.
    Query: {query}
    """
    res = model.generate_content(prompt)
    return res.text.lower()