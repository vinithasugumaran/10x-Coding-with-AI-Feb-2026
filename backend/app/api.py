from fastapi import APIRouter, HTTPException, status
from .models import Task, TaskCreate, TaskUpdate, TaskMove, TaskList, DeleteResponse
from .storage import storage

router = APIRouter()


@router.get("/tasks", response_model=TaskList)
def get_tasks():
    """Get all tasks"""
    tasks = storage.get_all_tasks()
    return TaskList(tasks=tasks, total=len(tasks))


@router.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: str):
    """Get a single task by ID"""
    task = storage.get_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task


@router.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    """Create a new task"""
    if not task_data.title or not task_data.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Title is required"
        )
    return storage.create_task(task_data)


@router.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, task_data: TaskUpdate):
    """Update a task's title and/or description"""
    task = storage.update_task(task_id, task_data)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task


@router.patch("/tasks/{task_id}/move", response_model=Task)
def move_task(task_id: str, move_data: TaskMove):
    """Move a task to a different column"""
    # Validation is handled by Pydantic Literal type
    task = storage.move_task(task_id, move_data.column)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task


@router.delete("/tasks/{task_id}", response_model=DeleteResponse)
def delete_task(task_id: str):
    """Delete a task"""
    deleted = storage.delete_task(task_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return DeleteResponse(deleted=True)
