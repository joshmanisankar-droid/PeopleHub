from app.models.user import User
from app.extensions import db


def get_admin_token(client):
    # Register user
    client.post(
        "/api/v1/auth/register",
        json={
            "username": "admin",
            "email": "admin@example.com",
            "password": "Password123"
        }
    )

    # Promote to admin
    with client.application.app_context():
        user = User.query.filter_by(username="admin").first()
        user.role = "admin"
        db.session.commit()

    # Login
    response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "admin",
            "password": "Password123"
        }
    )

    return response.get_json()["access_token"]