def test_register_user(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "josh",
            "email": "josh@example.com",
            "password": "Password123"
        }
    )

    assert response.status_code == 201


def test_duplicate_registration(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "josh",
            "email": "josh@example.com",
            "password": "Password123"
        }
    )

    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "josh",
            "email": "josh@example.com",
            "password": "Password123"
        }
    )

    assert response.status_code in [400, 409]


def test_login_user(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "josh",
            "email": "josh@example.com",
            "password": "Password123"
        }
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "josh",
            "password": "Password123"
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert "access_token" in data