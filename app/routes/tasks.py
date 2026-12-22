"""Task creation and collection routes."""

from fastapi import APIRouter, status

from app.dependencies import Store
from app.models import Task, TaskCreate

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, store: Store) -> Task:
    return store.create(payload)


@router.get("", response_model=list[Task])
def list_tasks(store: Store) -> list[Task]:
    return store.list_tasks()
