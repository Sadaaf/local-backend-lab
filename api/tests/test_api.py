from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

TOKEN = None


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_register():
    response = client.post(
        "/register",
        json={"name": "Aromin", "email": "aromin@email.com", "password": "pass123"},
    )
    data = response.json()[0]
    assert data[0] == "Aromin"
    assert data[1] == "aromin@email.com"
    assert data[2] == "user"


def test_login():
    global TOKEN
    response = client.post(
        "/login", json={"email": "aromin@email.com", "password": "pass123"}
    )
    TOKEN = response.json()
    assert TOKEN != None


def test_fail_login():
    response = client.post(
        "/login", json={"email": "aru@email.com", "password": "pass123"}
    )
    assert response.status_code == 401


def test_create_item_no_token():
    response = client.post("/items", json={"name": "socks", "price": 11})
    assert response.status_code == 422


def test_create_tem():
    response = client.post(
        "/items", json={"name": "Magpie", "price": 200}, headers={"X-TOKEN": TOKEN}
    )
    assert response.status_code == 200
