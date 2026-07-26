def test_home_route(client):
    response = client.get("/api/v1/")

    assert response.status_code == 200