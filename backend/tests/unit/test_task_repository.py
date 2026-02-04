import pytest
from sqlmodel import Session, SQLModel, create_engine
from ..src.models.task import Task
from ..src.repositories.task_repository import TaskRepository
from datetime import datetime

# Define a test database URL
DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, echo=False)

@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine) # Create tables
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine) # Drop tables after test

@pytest.mark.asyncio
async def test_create_task(session: Session):
    repo = TaskRepository(session)
    task_data = Task(user_id="test_user", title="Test Task", description="This is a test description")
    task = await repo.create_task(task_data)

    assert task.id is not None
    assert task.user_id == "test_user"
    assert task.title == "Test Task"
    assert task.description == "This is a test description"
    assert task.completed is False
    assert isinstance(task.created_at, datetime)
    assert isinstance(task.updated_at, datetime)

@pytest.mark.asyncio
async def test_get_task(session: Session):
    repo = TaskRepository(session)
    task_data = Task(user_id="test_user", title="Get Test Task")
    created_task = await repo.create_task(task_data)

    fetched_task = await repo.get_task(created_task.id)
    assert fetched_task == created_task

    not_found_task = await repo.get_task(999)
    assert not_found_task is None

@pytest.mark.asyncio
async def test_get_tasks_by_user(session: Session):
    repo = TaskRepository(session)
    user_id = "user_with_tasks"
    task1 = await repo.create_task(Task(user_id=user_id, title="Task 1"))
    task2 = await repo.create_task(Task(user_id=user_id, title="Task 2"))
    await repo.create_task(Task(user_id="other_user", title="Other Task"))

    user_tasks = await repo.get_tasks_by_user(user_id)
    assert len(user_tasks) == 2
    assert task1 in user_tasks
    assert task2 in user_tasks

@pytest.mark.asyncio
async def test_update_task(session: Session):
    repo = TaskRepository(session)
    task_data = Task(user_id="test_user", title="Old Title", description="Old Description")
    created_task = await repo.create_task(task_data)

    created_task.title = "New Title"
    created_task.completed = True
    updated_task = await repo.update_task(created_task)

    assert updated_task.title == "New Title"
    assert updated_task.completed is True
    assert updated_task.updated_at > updated_task.created_at

@pytest.mark.asyncio
async def test_delete_task(session: Session):
    repo = TaskRepository(session)
    task_data = Task(user_id="test_user", title="Task to delete")
    created_task = await repo.create_task(task_data)

    await repo.delete_task(created_task.id)
    deleted_task = await repo.get_task(created_task.id)
    assert deleted_task is None
