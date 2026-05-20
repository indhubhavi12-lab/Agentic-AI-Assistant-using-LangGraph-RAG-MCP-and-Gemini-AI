from fastapi import FastAPI
from workflows.graph import app

api = FastAPI()

@api.get("/")
def home():

    return {
        "message": "Agentic AI Assistant Running"
    }

@api.post("/task")
def execute_task(task: str):

    result = app.invoke({
        "task": task
    })

    return result