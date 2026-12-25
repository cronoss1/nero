"""Testes do histórico de conversas (criar, listar, mensagens, apagar)."""

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_create_and_list_conversation():
    created = client.post(
        "/api/v1/chat/conversations",
        json={"title": "Teste histórico", "task_id": None},
    ).json()
    try:
        assert created["id"]
        assert created["title"] == "Teste histórico"
        listed = client.get("/api/v1/chat/conversations").json()
        assert any(c["id"] == created["id"] for c in listed)
        assert client.get(
            f"/api/v1/chat/conversations/{created['id']}/messages"
        ).json() == []
    finally:
        client.delete(f"/api/v1/chat/conversations/{created['id']}")


def test_delete_conversation():
    created = client.post("/api/v1/chat/conversations", json={}).json()
    assert client.delete(f"/api/v1/chat/conversations/{created['id']}").status_code == 204
    assert client.get(
        f"/api/v1/chat/conversations/{created['id']}/messages"
    ).status_code == 404
    assert client.delete(f"/api/v1/chat/conversations/{created['id']}").status_code == 404
