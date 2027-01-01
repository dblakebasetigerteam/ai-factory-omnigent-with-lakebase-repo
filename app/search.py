"""Search task titles and descriptions."""

from app.models import Task


def search_tasks(tasks: list[Task], query: str) -> list[Task]:
    folded_query = query.casefold()
    return [
        task
        for task in tasks
        if folded_query in task.title.casefold() or folded_query in task.description.casefold()
    ]
