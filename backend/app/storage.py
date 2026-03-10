from typing import Optional
from datetime import datetime
import uuid
from .models import Task, TaskCreate, TaskUpdate


class InMemoryStorage:
    """In-memory storage for tasks"""
    
    def __init__(self):
        self.tasks: dict[str, Task] = {}
    
    def create_task(self, task_data: TaskCreate) -> Task:
        """Create a new task"""
        task_id = str(uuid.uuid4())
        now = datetime.now()
        
        task = Task(
            id=task_id,
            title=task_data.title,
            description=task_data.description,
            column="todo",
            created_at=now,
            updated_at=now
        )
        
        self.tasks[task_id] = task
        return task
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a task by ID"""
        return self.tasks.get(task_id)
    
    def get_all_tasks(self) -> list[Task]:
        """Get all tasks"""
        return list(self.tasks.values())
    
    def update_task(self, task_id: str, task_data: TaskUpdate) -> Optional[Task]:
        """Update a task's title and/or description"""
        task = self.tasks.get(task_id)
        if not task:
            return None
        
        # Update only provided fields
        if task_data.title is not None:
            task.title = task_data.title
        if task_data.description is not None:
            task.description = task_data.description
        
        task.updated_at = datetime.now()
        return task
    
    def move_task(self, task_id: str, column: str) -> Optional[Task]:
        """Move a task to a different column"""
        task = self.tasks.get(task_id)
        if not task:
            return None
        
        task.column = column
        task.updated_at = datetime.now()
        return task
    
    def delete_task(self, task_id: str) -> bool:
        """Delete a task"""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
    
    def clear(self):
        """Clear all tasks (useful for testing)"""
        self.tasks.clear()


# Global storage instance
storage = InMemoryStorage()
