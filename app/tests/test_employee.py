import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def get_token(client):
    response = client.post(
        "/api/login",
        json={
            "username": "srinithi9313@gmail.com",   # அல்லது DB-ல இருக்கும் username
            "password": "Sri@9313"
        }
    )

    assert response.status_code == 200

    data = response.get_json()
    return data["access_token"]


def test_create_employee(client):
    token = get_token(client)

    response = client.post(
        "/api/employees",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "name": "Arun",
            "email": "arun@gmail.com",
            "phone": "9876543210",
            "salary": 50000,
            "department": "IT"
        }
    )

    assert response.status_code == 201


def test_get_employees(client):
    token = get_token(client)

    response = client.get(
        "/api/employees",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200


def test_update_employee(client):
    token = get_token(client)

    response = client.put(
        "/api/employees/1",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "salary": 60000
        }
    )

    assert response.status_code == 200


def test_delete_employee(client):
    token = get_token(client)

    response = client.delete(
        "/api/employees/1",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
