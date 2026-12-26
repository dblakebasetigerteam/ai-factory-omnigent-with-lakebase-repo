def test_search_casefold_preserves_tasks_and_order(client):
    title_match = client.post("/tasks", json={"title": "Pack Lunch"}).json()
    description_match = client.post(
        "/tasks", json={"title": "Shop", "description": "Buy LUNCH"}
    ).json()
    both = client.post(
        "/tasks", json={"title": "Lunch break", "description": "Late Lunch"}
    ).json()
    street = client.post("/tasks", json={"title": "Walk down Straße"}).json()

    response = client.get("/reports/search", params={"q": "lunch"})
    assert response.status_code == 200
    assert response.json() == [title_match, description_match, both]
    assert client.get("/reports/search", params={"q": "BrEaK"}).json() == [both]
    assert client.get("/reports/search", params={"q": "STRASSE"}).json() == [street]
    assert client.get("/reports/search", params={"q": "dinner"}).json() == []
