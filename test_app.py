import pytest

import app as app_module


@pytest.fixture
def client():
    app_module.NOTES.clear()
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def test_health_returns_ok(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_create_note(client):
    resp = client.post("/notes", json={"text": "hello"})
    assert resp.status_code == 201
    assert resp.get_json() == {"id": 1, "text": "hello"}


def test_create_note_strips_whitespace(client):
    resp = client.post("/notes", json={"text": "  hi  "})
    assert resp.get_json()["text"] == "hi"


def test_create_note_missing_text(client):
    resp = client.post("/notes", json={})
    assert resp.status_code == 400


def test_list_notes(client):
    client.post("/notes", json={"text": "a"})
    client.post("/notes", json={"text": "b"})
    resp = client.get("/notes")
    assert [n["text"] for n in resp.get_json()] == ["a", "b"]
