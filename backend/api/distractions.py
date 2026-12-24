"""Rotas de distrações: sites e programas bloqueados."""

import subprocess

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.blocker import service as blocker
from database.db import get_connection

router = APIRouter(prefix="/api/v1/distractions", tags=["distractions"])


class DistractionIn(BaseModel):
    type: str  # "site" ou "programa"
    value: str


def _apply(item: dict) -> None:
    try:
        if item["type"] == "site":
            if item["active"]:
                blocker.block_site(item["value"])
            else:
                blocker.unblock_site(item["value"])
        elif item["type"] == "programa":
            if item["active"]:
                blocker.block_program(item["value"])
            else:
                blocker.unblock_program(item["value"])
    except (OSError, subprocess.CalledProcessError) as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Não foi possível aplicar o bloqueio: {exc}. "
                   "Rode o terminal como administrador.",
        ) from exc


@router.get("")
def list_distractions():
    conn = get_connection()
    try:
        return [dict(r) for r in conn.execute(
            "SELECT * FROM distractions ORDER BY id DESC").fetchall()]
    finally:
        conn.close()


@router.post("", status_code=201)
def create_distraction(body: DistractionIn):
    if body.type not in ("site", "programa"):
        raise HTTPException(status_code=422, detail="Tipo inválido: use 'site' ou 'programa'.")
    value = body.value.strip()
    if not value:
        raise HTTPException(status_code=422, detail="Valor vazio.")
    if body.type == "site":
        value = blocker.normalize_domain(value)
    else:
        value = blocker.normalize_program(value)
    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO distractions (type, value, active) VALUES (?, ?, 1)",
            (body.type, value),
        )
        conn.commit()
        item = dict(conn.execute(
            "SELECT * FROM distractions WHERE id = ?", (cur.lastrowid,)).fetchone())
    finally:
        conn.close()
    _apply(item)
    return item


@router.put("/{item_id}")
def toggle_distraction(item_id: int, active: bool = True):
    conn = get_connection()
    try:
        cur = conn.execute(
            "UPDATE distractions SET active = ? WHERE id = ?",
            (1 if active else 0, item_id),
        )
        conn.commit()
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Distração não encontrada.")
        item = dict(conn.execute(
            "SELECT * FROM distractions WHERE id = ?", (item_id,)).fetchone())
    finally:
        conn.close()
    _apply(item)
    return item


@router.delete("/{item_id}", status_code=204)
def delete_distraction(item_id: int):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM distractions WHERE id = ?", (item_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Distração não encontrada.")
        conn.execute("DELETE FROM distractions WHERE id = ?", (item_id,))
        conn.commit()
    finally:
        conn.close()
    _apply(dict(row) | {"active": 0})
