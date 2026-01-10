from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from typing import List,Annotated
from app.core.database import get_db
from app.core.auth import get_current_user, AuthUser, require_view, require_create, require_edit, require_delete
from app.models.task import Task, TaskStatus    
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse, TaskStatusUpdate


router = APIRouter(prefix="/api/tasks", tags=["tasks"])

@router.get("", response_model=List[TaskResponse])
def list_tasks(user: AuthUser = Depends(require_view), db: Session = Depends(get_db)):
    tasks = db.query(Task).filter(Task.org_id == user.org_id).all()
    return tasks

@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(user: AuthUser = Depends(require_create), db: Session = Depends(get_db), task_in: TaskCreate = ...):
    new_task = Task(
        title=task_in.title,
        description=task_in.description,
        status=task_in.status,
        org_id=user.org_id,
        created_by=user.user_id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: str, user: AuthUser = Depends(require_view), db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id, Task.org_id == user.org_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id:str, user:AuthUser = Depends(require_edit), db:Session = Depends(require_edit), task_in:TaskUpdate=...):
    task = db.query(Task).filter(Task.id == task_id, Task.org_id == user.org_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    if task_in.title is not None:
        task.title = task_in.title
    if task_in.description is not None:
        task.description = task_in.description
    if task_in.status is not None:
        task.status = task_in.status

    db.commit()
    db.refresh(task)
    return task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:str, user:AuthUser = Depends(require_delete), db:Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id, Task.org_id == user.org_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    db.delete(task)
    db.commit()
    return None