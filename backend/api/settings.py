"""Rotas de configurações e status do OpenCode."""

from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.ai.opencode import OpenCodeProvider
from database.db import get_connection

router = APIRouter(prefix="/api/v1/settings", tags=["settings"])


class SettingIn(BaseModel):
    value: str


@router.get("")
def get_settings():
    conn = get_connection()
    try:
        return {r["key"]: r["value"] for r in conn.execute("SELECT * FROM settings")}
    finally:
        conn.close()


@router.put("/{key}")
def set_setting(key: str, body: SettingIn):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO settings (key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, body.value),
        )
        conn.commit()
    finally:
        conn.close()
    return {"key": key, "value": body.value}


@router.get("/opencode/status")
def opencode_status():
    provider = OpenCodeProvider()
    return {
        "connected": provider.test_connection(),
        "models": provider.list_models(),
    }
