from database import conn,cursor
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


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
    cursor.execute("UPDATE tasks SET title=?,description=?,completed=? WHERE id=?",(updated_task.title,updated_task.description,updated_task.completed,task_id))
    conn.commit()
  
    return {"message":"Task updated Successfully"}



@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    cursor.execute("Delete from tasks where id=?",(task_id,))
    conn.commit()
    if(cursor.rowcount==0):
        return {"error":"Task not found"}
    return {"message":"Task deleted Successfully"}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    cursor.execute("Select * from tasks where id=?",(task_id,))
    
    row=cursor.fetchone()
    if row is None:
        return{"error":"Task not found!!"}
    return{"id":row[0],"title":row[1],"description":row[2],"Completed status":bool(row[3])}  