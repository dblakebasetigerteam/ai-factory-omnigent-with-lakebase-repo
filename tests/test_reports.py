import pytest


def test_search_title_and_description(client):
    title_match = client.post("/tasks", json={"title": "Pack fruit"}).json()
    description_match = client.post(
        "/tasks", json={"title": "Shop", "description": "Buy fruit"}
    ).json()
    client.post("/tasks", json={"title": "Walk"})
    response = client.get("/reports/search", params={"q": "fruit"})
    assert response.status_code == 200
    assert response.json() == [title_match, description_match]


def test_search_without_matches(client):
    client.post("/tasks", json={"title": "Walk"})
    assert client.get("/reports/search", params={"q": "swim"}).json() == []


@pytest.mark.parametrize("params", [{}, {"q": ""}, {"q": "x" * 121}])
def test_invalid_search(client, params):
    assert client.get("/reports/search", params=params).status_code == 422
