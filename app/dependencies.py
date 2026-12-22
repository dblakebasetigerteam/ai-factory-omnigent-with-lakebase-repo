"""Access application-owned state through FastAPI dependency injection."""

from typing import Annotated

from fastapi import Depends, Request

from app.store import TaskStore


def get_store(request: Request) -> TaskStore:
    return request.app.state.task_store


Store = Annotated[TaskStore, Depends(get_store)]
