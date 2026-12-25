from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_client():
    response1 = client.get("/")
    response2 = client.get("/health")

    assert response1.status_code == 200
    assert response2.status_code == 200
    assert response2.json() == {"status": "ok"}