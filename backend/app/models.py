from pydantic import BaseModel, Field, field_validator
from typing import Optional, Literal
from datetime import datetime
import uuid


class TaskBase(BaseModel):
    """Base model for task data"""
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class TaskCreate(TaskBase):
    """Model for creating a new task"""
    pass


class TaskUpdate(BaseModel):
    """Model for updating task properties"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class TaskMove(BaseModel):
    """Model for moving a task between columns"""
    column: Literal["todo", "in_progress", "done"]


class Task(TaskBase):
    """Complete task model with all fields"""
    id: str
    column: Literal["todo", "in_progress", "done"] = "todo"
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TaskList(BaseModel):
    """Response model for list of tasks"""
    tasks: list[Task]
    total: int


class DeleteResponse(BaseModel):
    """Response for delete operation"""
    deleted: bool
