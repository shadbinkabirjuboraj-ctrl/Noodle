
from fastapi.testclient import TestClient

from app.main import app
from app.dependencies.auth import get_current_user


client = TestClient(app)


# =========================
# MOCK SUPABASE CLIENT
# =========================

class FakeResponse:
    data = []


class FakeQuery:
    def select(self, *args):
        return self

    def eq(self, *args):
        return self

    def execute(self):
        return FakeResponse()


class FakeClient:
    def table(self, *args):
        return FakeQuery()


# =========================
# BASIC TESTS
# =========================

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


# =========================
# MODULE CREATION TEST
# =========================

def test_create_module_invalid_input():
    app.dependency_overrides[get_current_user] = (
        lambda: (None, None)
    )

    try:
        response = client.post(
            "/modules/create",
            data={}
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 400


# =========================
# MODULE EDIT TESTS
# =========================

def test_edit_missing_module():
    fake_client = FakeClient()

    app.dependency_overrides[get_current_user] = (
        lambda: (fake_client, None)
    )

    try:
        response = client.get(
            "/modules/nonexistent-module-id/edit"
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 404


def test_update_missing_module():
    fake_client = FakeClient()

    app.dependency_overrides[get_current_user] = (
        lambda: (fake_client, None)
    )

    try:
        response = client.post(
            "/modules/nonexistent-module-id/edit",
            data={
                "name": "Test Module",
                "module_type": "individual",
                "deadline": "2027-07-01"
            }
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 404
