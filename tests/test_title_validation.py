import pytest


@pytest.mark.parametrize("title", ["   ", "\t", "\n", " \t\n ", " " + "x" * 121 + " "])
def test_invalid_title_does_not_create_task_or_consume_id(client, title):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 422
    assert client.get("/tasks").json() == []

    created = client.post("/tasks", json={"title": "First"})
    assert created.status_code == 201
    assert created.json()["id"] == 1


@pytest.mark.parametrize("title", ["Plan  lunch", "x" * 120])
def test_title_is_trimmed_before_validation_and_storage(client, title):
    response = client.post("/tasks", json={"title": f" \t{title}\n "})
    assert response.status_code == 201
    assert response.json()["title"] == title
    assert client.get("/tasks").json()[0]["title"] == title
