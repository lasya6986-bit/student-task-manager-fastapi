from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
tasks = []

# Define the task structure
class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False

@app.get("/")
def read_root():
    return {"message": "Hello Lasya"}

@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task created successfully", "task": task}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for i, task in enumerate(tasks):
        if task.id == task_id:
            tasks[i] = updated_task
            return {"message": "Task updated", "task": updated_task}
    return {"error": "Task not found"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task.id == task_id:
            tasks.pop(i)
            return {"message": "Task deleted"}
    return {"error": "Task not found"}