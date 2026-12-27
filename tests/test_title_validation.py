import pytest


@pytest.mark.parametrize("title", ["   ", "\t\t", "\n\n", " \t\n \t", "\r\n"])
def test_whitespace_only_title_rejected(client, title):
    assert client.post("/tasks", json={"title": title}).status_code == 422


def test_rejected_title_does_not_consume_id(client):
    client.post("/tasks", json={"title": "  \t "})
    resp = client.post("/tasks", json={"title": "real"})
    assert resp.status_code == 201
    first = resp.json()["id"]
    resp2 = client.post("/tasks", json={"title": "next"})
    assert resp2.json()["id"] == first + 1
    assert [t["title"] for t in client.get("/tasks").json()] == ["real", "next"]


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
