from database import conn,cursor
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
    cursor.execute("Select * from tasks")
    rows=cursor.fetchall()

    tasks_list=[]
    for row in rows:
        tasks_list.append({
            "id":row[0],
            "title":row[1],
             "description":row[2],
             "completed":bool(row[3])
        })
    return {"tasks": tasks_list}    

@app.post("/tasks")
def create_task(task: Task):
    cursor.execute("Insert into tasks(id,title,description,completed) values (?,?,?,?)",(task.id,task.title,task.description,task.completed))
    conn.commit()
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