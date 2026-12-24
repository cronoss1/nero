"""Testes da API de tarefas (usa o banco real, cria e apaga)."""

import pytest
from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


@pytest.fixture
def task():
    created = client.post(
        "/api/v1/tasks",
        json={"title": "Tarefa de teste pytest", "priority": "alta"},
    ).json()
    yield created
    client.delete(f"/api/v1/tasks/{created['id']}")


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_create_task(task):
    assert task["title"] == "Tarefa de teste pytest"
    assert task["priority"] == "alta"
    assert task["status"] == "pendente"


def test_get_task(task):
    assert client.get(f"/api/v1/tasks/{task['id']}").json()["id"] == task["id"]


def test_update_status(task):
    resp = client.put(f"/api/v1/tasks/{task['id']}", json={"status": "concluida"})
    assert resp.json()["status"] == "concluida"


def test_delete_task(task):
    assert client.delete(f"/api/v1/tasks/{task['id']}").status_code == 204
    assert client.get(f"/api/v1/tasks/{task['id']}").status_code == 404


def test_create_without_title():
    assert client.post("/api/v1/tasks", json={"title": ""}).status_code == 422


def test_home_summary():
    resp = client.get("/api/v1/home/summary")
    assert resp.status_code == 200
    assert "counts" in resp.json()
