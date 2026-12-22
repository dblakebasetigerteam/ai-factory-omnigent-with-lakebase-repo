import pytest


def test_create_list_and_get_task(client):
    response = client.post("/tasks", json={"title": "Pack lunch", "description": "Bring fruit"})
    assert response.status_code == 201
    task = response.json()
    assert task == {
        "id": 1,
        "title": "Pack lunch",
        "description": "Bring fruit",
        "completed": False,
    }
    assert client.get("/tasks").json() == [task]
    assert client.get(f"/tasks/{task['id']}").json() == task


def test_default_description(client):
    response = client.post("/tasks", json={"title": "Walk"})
    assert response.status_code == 201
    assert response.json()["description"] == ""


def test_list_is_empty_in_new_app(client):
    assert client.get("/tasks").json() == []


def test_creation_order_and_ids_after_deletion(client):
    first = client.post("/tasks", json={"title": "First"}).json()
    second = client.post("/tasks", json={"title": "Second"}).json()
    client.delete(f"/tasks/{first['id']}")
    third = client.post("/tasks", json={"title": "Third"}).json()
    assert first["id"] < second["id"] < third["id"]
    assert client.get("/tasks").json() == [second, third]


def test_delete_task(client):
    task = client.post("/tasks", json={"title": "Temporary"}).json()
    response = client.delete(f"/tasks/{task['id']}")
    assert response.status_code == 204
    assert response.content == b""
    assert client.get(f"/tasks/{task['id']}").status_code == 404
    assert client.get("/tasks").json() == []


@pytest.mark.parametrize("method", ["get", "delete"])
def test_missing_task(client, method):
    response = getattr(client, method)("/tasks/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"title": ""},
        {"title": "x" * 121},
        {"title": "Valid", "description": "x" * 1001},
        {"title": "Valid", "unexpected": True},
        {"title": 123},
    ],
)
def test_invalid_task_payload(client, payload):
    assert client.post("/tasks", json=payload).status_code == 422
    assert client.get("/tasks").json() == []


def test_maximum_lengths_are_accepted(client):
    payload = {"title": "x" * 120, "description": "y" * 1000}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == payload["title"]
    assert response.json()["description"] == payload["description"]
