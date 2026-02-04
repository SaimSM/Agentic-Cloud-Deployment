from typing import List, Optional
from datetime import datetime # Import datetime
from sqlmodel import Session, select
from ..models.task import Task
from ..events.task_publisher import publish_task_event # Import the publisher

class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    async def create_task(self, task: Task) -> Task:
        task.created_at = datetime.utcnow()
        task.updated_at = datetime.utcnow()
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        await publish_task_event("task.created", task.model_dump()) # Publish event
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        return self.session.get(Task, task_id)

    def get_tasks_by_user(self, user_id: str) -> List[Task]:
        statement = select(Task).where(Task.user_id == user_id)
        return self.session.exec(statement).all()

    async def update_task(self, task: Task) -> Task:
        task.updated_at = datetime.utcnow() # Update timestamp here
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        await publish_task_event("task.updated", task.model_dump()) # Publish event
        return task

    async def delete_task(self, task_id: int):
        task = self.session.get(Task, task_id)
        if task:
            self.session.delete(task)
            self.session.commit()
            await publish_task_event("task.deleted", task.model_dump()) # Publish event