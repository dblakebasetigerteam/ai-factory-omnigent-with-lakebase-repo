"""Search task titles and descriptions."""

from app.models import Task


def search_tasks(tasks: list[Task], query: str) -> list[Task]:
    return [task for task in tasks if query in task.title or query in task.description]
