"""Read-only task reports."""

from typing import Annotated

from fastapi import APIRouter, Query

from app.dependencies import Store
from app.models import Task
from app.search import search_tasks

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/search", response_model=list[Task])
def search(store: Store, q: Annotated[str, Query(min_length=1, max_length=120)]) -> list[Task]:
    return search_tasks(store.list_tasks(), q)
