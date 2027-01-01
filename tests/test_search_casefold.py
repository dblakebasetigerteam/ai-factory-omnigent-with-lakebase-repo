import pytest


@pytest.mark.parametrize(
    ("payload", "query"),
    [
        ({"title": "Pack Lunch"}, "lunch"),
        ({"title": "Pack", "description": "Bring LUNCH"}, "lunch"),
        ({"title": "pack lunch"}, "LuNcH"),
        ({"title": "Pack", "description": "bring lunch"}, "LuNcH"),
        ({"title": "Walk along Straße"}, "STRASSE"),
        ({"title": "Walk", "description": "Follow STRASSE"}, "Straße"),
    ],
)
def test_search_casefolds_title_description_and_query(client, payload, query):
    created = client.post("/tasks", json=payload)
    assert created.status_code == 201
    task = created.json()

    response = client.get("/reports/search", params={"q": query})

    assert response.status_code == 200
    assert response.json() == [task]
    assert client.get(f"/tasks/{task['id']}").json() == task


def test_search_preserves_text_order_and_unique_matches(client):
    payloads = [
        {"title": "Shop", "description": "Buy LUNCH"},
        {"title": "Walk", "description": "Bring Water"},
        {"title": "Pack Lunch", "description": "Bring Fruit"},
        {"title": "Eat LuNcH", "description": "Enjoy LUNCH"},
    ]
    tasks = []
    for payload in payloads:
        created = client.post("/tasks", json=payload)
        assert created.status_code == 201
        tasks.append(created.json())

    response = client.get("/reports/search", params={"q": "lunch"})

    assert response.status_code == 200
    assert response.json() == [tasks[0], tasks[2], tasks[3]]
    assert client.get("/tasks").json() == tasks


def test_casefolded_search_without_matches(client):
    created = client.post("/tasks", json={"title": "Pack Lunch", "description": "Bring Fruit"})
    assert created.status_code == 201

    response = client.get("/reports/search", params={"q": "DiNnEr"})

    assert response.status_code == 200
    assert response.json() == []
