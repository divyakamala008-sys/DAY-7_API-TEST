
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_note():
    response = client.post(
        "/notes",
        json={
            "title": "Test Note",
            "content": "Testing FastAPI"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Test Note"


def test_get_notes():
    response = client.get("/notes")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_note():
    create_response = client.post(
        "/notes",
        json={
            "title": "Old Title",
            "content": "Old Content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.put(
        f"/notes/{note_id}",
        json={
            "title": "New Title",
            "content": "Updated Content"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "New Title"


def test_delete_note():
    create_response = client.post(
        "/notes",
        json={
            "title": "Delete Note",
            "content": "Testing Delete"
        }
    )

    note_id = create_response.json()["id"]

    response = client.delete(f"/notes/{note_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Note deleted successfully"


def test_note_not_found():
    response = client.get("/notes/999999")

    assert response.status_code == 404


def test_invalid_note():
    response = client.post(
        "/notes",
        json={
            "title": "Test"
        }
    )

    assert response.status_code == 422
