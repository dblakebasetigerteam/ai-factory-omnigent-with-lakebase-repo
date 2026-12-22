"""Process-local storage. Each application instance owns its own store."""

from threading import Lock

from app.models import Task, TaskCreate


class TaskStore:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1
        self._lock = Lock()

    def create(self, payload: TaskCreate) -> Task:
        with self._lock:
            task = Task(id=self._next_id, **payload.model_dump())
            self._tasks[task.id] = task
            self._next_id += 1
            return task.model_copy(deep=True)

    def list_tasks(self) -> list[Task]:
        with self._lock:
            return [task.model_copy(deep=True) for task in self._tasks.values()]

    def get(self, task_id: int) -> Task | None:
        with self._lock:
            task = self._tasks.get(task_id)
            return task.model_copy(deep=True) if task is not None else None

    def delete(self, task_id: int) -> bool:
        with self._lock:
            return self._tasks.pop(task_id, None) is not None
