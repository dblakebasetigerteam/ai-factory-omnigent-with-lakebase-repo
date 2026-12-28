import pytest


@pytest.mark.parametrize("title", ["   ", "\t\t", "\n\n", " \t\n \t", "\r\n"])
def test_whitespace_only_title_rejected(client, title):
    assert client.post("/tasks", json={"title": title}).status_code == 422


def test_rejected_title_does_not_consume_id(client):
    first = client.post("/tasks", json={"title": "first"})
    assert first.status_code == 201
    rejected = client.post("/tasks", json={"title": "  \t\n "})
    assert rejected.status_code == 422
    assert [t["title"] for t in client.get("/tasks").json()] == ["first"]
    second = client.post("/tasks", json={"title": "second"})
    assert second.status_code == 201
    assert second.json()["id"] == first.json()["id"] + 1
    assert [t["title"] for t in client.get("/tasks").json()] == ["first", "second"]


def test_title_is_stripped(client):
    resp = client.post("/tasks", json={"title": "  \tBuy milk\n "})
    assert resp.status_code == 201
    assert resp.json()["title"] == "Buy milk"


def test_internal_whitespace_preserved(client):
    resp = client.post("/tasks", json={"title": " Plan  lunch "})
    assert resp.json()["title"] == "Plan  lunch"


def test_length_limit_applies_to_stripped_title(client):
    ok = client.post("/tasks", json={"title": "  " + "a" * 120 + "  "})
    assert ok.status_code == 201
    assert ok.json()["title"] == "a" * 120
    assert client.post("/tasks", json={"title": " " + "a" * 121 + " "}).status_code == 422
