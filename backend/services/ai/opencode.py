"""Conector OpenCode: usa a API local do OpenCode (v2, /api).

O OpenCode já tem as assinaturas do usuário configuradas, então o NERO
não precisa de nenhuma chave nova. A base pode ser ajustada em
NERO_OPENCODE_URL (padrão: http://127.0.0.1:4096) e a senha em
NERO_OPENCODE_PASSWORD (padrão: ~/.config/opencode/service.json).

Fluxo: POST /api/session -> POST /api/session/{id}/prompt ->
polling em GET /api/session/{id}/message até a resposta do assistente.
"""

import json
import os
import time
from pathlib import Path

import httpx

from backend.services.ai.provider import AIProvider

BASE_URL = os.environ.get("NERO_OPENCODE_URL", "http://127.0.0.1:4096")


def _password() -> str:
    if os.environ.get("NERO_OPENCODE_PASSWORD"):
        return os.environ["NERO_OPENCODE_PASSWORD"]
    path = Path.home() / ".config" / "opencode" / "service.json"
    try:
        return json.loads(path.read_text(encoding="utf-8")).get("password", "")
    except (OSError, ValueError):
        return ""


class OpenCodeProvider(AIProvider):
    def __init__(self, base_url: str = BASE_URL, timeout: float = 60.0):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.password = _password()

    def _auth(self) -> tuple[str, str]:
        return ("opencode", self.password)

    def list_models(self) -> list[dict]:
        try:
            with httpx.Client(timeout=self.timeout) as client:
                resp = client.get(f"{self.base_url}/api/model", auth=self._auth())
                resp.raise_for_status()
                data = resp.json()
        except Exception:
            return []
        items = data.get("data", []) if isinstance(data, dict) else data
        models = []
        for item in items if isinstance(items, list) else []:
            models.append(
                {
                    "id": item.get("id") or "",
                    "name": item.get("name") or item.get("id") or "",
                    "provider": item.get("providerID") or "opencode",
                }
            )
        return models

    def chat(self, messages: list[dict], model: str | None = None) -> str:
        text = "\n\n".join(
            f"[{m.get('role', 'user')}] {m.get('content', '')}" for m in messages
        )
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(
                f"{self.base_url}/api/session",
                json={"title": "NERO"},
                auth=self._auth(),
            )
            resp.raise_for_status()
            session_id = resp.json().get("data", {}).get("id")
            if not session_id:
                raise RuntimeError("OpenCode não retornou uma sessão.")
            payload: dict = {"text": text}
            if model:
                provider, _, model_id = model.partition("/")
                payload["model"] = {"id": model_id or model, "providerID": provider or "opencode"}
            resp = client.post(
                f"{self.base_url}/api/session/{session_id}/prompt",
                json=payload,
                auth=self._auth(),
            )
            resp.raise_for_status()
            deadline = time.time() + self.timeout
            while time.time() < deadline:
                resp = client.get(
                    f"{self.base_url}/api/session/{session_id}/message",
                    auth=self._auth(),
                )
                resp.raise_for_status()
                for msg in resp.json().get("data", []):
                    if msg.get("type") != "assistant" or not msg.get("finish"):
                        continue
                    parts = [
                        p.get("text", "")
                        for p in msg.get("content", [])
                        if p.get("type") == "text"
                    ]
                    answer = "".join(parts).strip()
                    if answer:
                        return answer
                time.sleep(1)
        raise RuntimeError("OpenCode não respondeu a tempo.")

    def test_connection(self) -> bool:
        try:
            with httpx.Client(timeout=5.0) as client:
                resp = client.get(f"{self.base_url}/api/model", auth=self._auth())
                return resp.status_code == 200
        except Exception:
            return False
