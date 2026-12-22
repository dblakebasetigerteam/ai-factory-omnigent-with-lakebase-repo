from app.models import TaskCreate
from app.store import TaskStore


def test_returned_tasks_cannot_mutate_store():
    store = TaskStore()
    created = store.create(TaskCreate(title="Original"))
    created.title = "Changed"
    listed = store.list_tasks()
    listed[0].title = "Changed again"
    fetched = store.get(created.id)
    assert fetched is not None
    fetched.title = "Changed once more"
    assert store.get(created.id).title == "Original"
