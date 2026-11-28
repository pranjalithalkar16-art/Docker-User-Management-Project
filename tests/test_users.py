from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)


def test_user_crud():
    unique_email = f"{uuid.uuid4().hex}@example.com"

    # Create user
    response = client.post(
        "/users/",
        json={
            "first_name": "Test",
            "last_name": "User",
            "email": unique_email,
            "phone": "9876543210"
        }
    )

    assert response.status_code == 201
    user_id = response.json()["id"]

    # Get all users
    response = client.get("/users/")
    assert response.status_code == 200

    # Get user by ID
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["email"] == unique_email

    # Update user
    response = client.put(
        f"/users/{user_id}",
        json={"first_name": "Updated"}
    )
    assert response.status_code == 200
    assert response.json()["first_name"] == "Updated"

    # Delete user
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 200

    # Check deleted user
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 404