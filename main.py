from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Optional, List

from database import engine, get_db, Base
from models import Task
from schemas import TaskCreate, TaskResponse, TaskStatusUpdate

# Create tables in the database on startup
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Task Manager API is running"}

@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks(skip: int = 0, limit: Optional[int] = None, db: Session = Depends(get_db)):
    """
    Get all tasks or a subset of tasks by specifying skip and limit.
    """
    query = db.query(Task).order_by(Task.id)
    if limit is not None:
        return query.offset(skip).limit(limit).all()
    return query.offset(skip).all()

@app.post("/tasks", response_model=TaskResponse)
def add_task(task: TaskCreate, db: Session = Depends(get_db)):
    """
    Add a new task.
    """
    new_task = Task(description=task.description, is_complete=task.is_complete)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """
    Get a specific task by its ID.
    """
    task = db.query(Task).filter(Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task_status(task_id: int, status_update: TaskStatusUpdate, db: Session = Depends(get_db)):
    """
    Update the status of a specific task.
    """
    task = db.query(Task).filter(Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    task.is_complete = status_update.is_complete
    db.commit()
    db.refresh(task)
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """
    Delete a specific task. Reassigns IDs sequentially to fill gaps.
    """
    task = db.query(Task).filter(Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()

    # Reassign sequential IDs to fill gaps
    remaining_tasks = db.query(Task).order_by(Task.id).all()
    for new_id, t in enumerate(remaining_tasks):
        t.id = new_id
    db.commit()

    # Reset MySQL auto-increment to next available ID
    next_id = len(remaining_tasks)
    db.execute(text(f"ALTER TABLE tasks AUTO_INCREMENT = {next_id}"))
    db.commit()

    return {"message": "Task deleted successfully"}
