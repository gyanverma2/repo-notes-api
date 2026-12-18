from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_repo_needs_login():
    assert client.get("/repos/octocat/hello-world").status_code == 401


def test_clear_notes_needs_login():
    assert client.delete("/repos/octocat/hello-world/notes").status_code == 401
