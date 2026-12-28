from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_client():
    response1 = client.get("/")
    response2 = client.get("/health")

    assert response1.status_code == 200
    assert response2.status_code == 200
    assert response2.json() == {"status": "ok"}

def test_modules_redirect_when_logged_out():
    response = client.get(
        "/modules",
        follow_redirects=False
    )
    assert response.status_code == 303
    assert response.headers["location"] == "/auth/login"

def test_create_module_invalid_input():
    response = client.post(
        "/modules/create",
        data={},
        follow_redirects=False
    )
    assert response.status_code == 422