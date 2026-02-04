from sqlmodel import Session
from ..models.task import Task
from ..repositories.task_repository import TaskRepository
from typing import List, Optional

async def add_task(session: Session, user_id: str, title: str, description: str = None) -> Task:
    """
    Adds a new task for a given user.
    """
    task = Task(user_id=user_id, title=title, description=description)
    repo = TaskRepository(session)
    return await repo.create_task(task)

async def list_tasks(session: Session, user_id: str) -> List[Task]:
    """
    Lists all tasks for a given user.
    """
    repo = TaskRepository(session)
    return await repo.get_tasks_by_user(user_id)

async def update_task_mcp(session: Session, task_id: int, user_id: str, title: str = None, description: str = None, completed: bool = None) -> Task:
    """
    Updates an existing task for a given user.
    """
    repo = TaskRepository(session)
    task = await repo.get_task(task_id)
    if not task or task.user_id != user_id:
        # In a real scenario, this would raise an appropriate error for the MCP agent to handle
        raise ValueError(f"Task with ID {task_id} not found or does not belong to user {user_id}")
    
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if completed is not None:
        task.completed = completed
    
    return await repo.update_task(task)

async def complete_task(session: Session, task_id: int, user_id: str) -> Task:
    """
    Marks a task as completed for a given user.
    """
    repo = TaskRepository(session)
    task = await repo.get_task(task_id)
    if not task or task.user_id != user_id:
        raise ValueError(f"Task with ID {task_id} not found or does not belong to user {user_id}")
    task.completed = True
    return await repo.update_task(task)

async def delete_task(session: Session, task_id: int, user_id: str):
    """
    Deletes a task for a given user.
    """
    repo = TaskRepository(session)
    task = await repo.get_task(task_id)
    if not task or task.user_id != user_id:
        raise ValueError(f"Task with ID {task_id} not found or does not belong to user {user_id}")
    await repo.delete_task(task_id)