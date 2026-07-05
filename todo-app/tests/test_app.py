"""
Automated testing untuk Todo REST API.
Dijalankan secara lokal dengan: pytest
Juga dijalankan otomatis oleh GitHub Actions sebagai quality gate.
"""

import sys
import os

# Menambahkan folder source-code ke path agar app.py dapat diimpor
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source-code"))

import pytest
import app as app_module
from app import app, todos


@pytest.fixture
def client():
    app.config["TESTING"] = True
    todos.clear()
    app_module.next_id = 1
    with app.test_client() as client:
        yield client


def test_health_check(client):
    """Memastikan endpoint health check mengembalikan status healthy."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_index(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_todos_empty(client):
    response = client.get("/todos")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_todo(client):
    response = client.post("/todos", json={"title": "Belajar Docker"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Belajar Docker"
    assert data["completed"] is False
    assert data["id"] == 1


def test_create_todo_without_title(client):
    """Validasi input: title kosong harus ditolak (status 400)."""
    response = client.post("/todos", json={})
    assert response.status_code == 400


def test_get_todo_by_id(client):
    client.post("/todos", json={"title": "Belajar Compose"})
    response = client.get("/todos/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Belajar Compose"


def test_get_todo_not_found(client):
    response = client.get("/todos/999")
    assert response.status_code == 404


def test_update_todo(client):
    client.post("/todos", json={"title": "Belajar CI/CD"})
    response = client.put("/todos/1", json={"completed": True})
    assert response.status_code == 200
    assert response.get_json()["completed"] is True


def test_delete_todo(client):
    client.post("/todos", json={"title": "Hapus saya"})
    response = client.delete("/todos/1")
    assert response.status_code == 200

    response = client.get("/todos/1")
    assert response.status_code == 404
