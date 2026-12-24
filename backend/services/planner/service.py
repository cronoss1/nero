"""Planejador: divide uma tarefa em etapas com ajuda da IA.

As etapas são salvas no banco e podem ser marcadas como concluídas.
A IA pode sugerir ajustes, mas só aplica com autorização do usuário.
"""

import json
from datetime import datetime, timezone

from database.db import get_connection
from backend.services.ai.opencode import OpenCodeProvider
from backend.services.tasks import service as tasks_service


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def generate_plan(task_id: int, model: str | None = None) -> dict:
    task = tasks_service.get_task(task_id)
    if not task:
        raise ValueError("Tarefa não encontrada.")
    prompt = (
        f"Divida a tarefa '{task['title']}' em etapas práticas e curtas. "
        f"Descrição: {task.get('description') or '(sem descrição)'}. "
        "Responda APENAS com um JSON no formato: "
        '{"steps": [{"title": "...", "instructions": "..."}, ...]}'
    )
    provider = OpenCodeProvider()
    raw = provider.chat([{"role": "user", "content": prompt}], model=model)
    text = raw.strip()
    if text.startswith("```"):
        text = text.strip("`").split("\n", 1)[-1]
        if text.startswith("json"):
            text = text[4:].lstrip()
    try:
        steps = json.loads(text).get("steps", [])
    except json.JSONDecodeError:
        steps = [{"title": raw.strip()[:120], "instructions": raw.strip()}]
    if not steps:
        raise ValueError("A IA não retornou etapas. Tente novamente.")

    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO plans (task_id, created_at, source) VALUES (?, ?, 'opencode')",
            (task_id, _now()),
        )
        plan_id = cur.lastrowid
        for position, step in enumerate(steps, start=1):
            conn.execute(
                "INSERT INTO plan_steps (plan_id, position, title, instructions) "
                "VALUES (?, ?, ?, ?)",
                (plan_id, position, step.get("title", "Etapa"), step.get("instructions", "")),
            )
        conn.commit()
    finally:
        conn.close()
    return get_plan(plan_id)


def get_plan(plan_id: int) -> dict | None:
    conn = get_connection()
    try:
        plan = conn.execute("SELECT * FROM plans WHERE id = ?", (plan_id,)).fetchone()
        if not plan:
            return None
        steps = conn.execute(
            "SELECT * FROM plan_steps WHERE plan_id = ? ORDER BY position",
            (plan_id,),
        ).fetchall()
        return {
            "id": plan["id"],
            "task_id": plan["task_id"],
            "created_at": plan["created_at"],
            "steps": [dict(s) for s in steps],
        }
    finally:
        conn.close()


def list_plans_for_task(task_id: int) -> list[dict]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM plans WHERE task_id = ? ORDER BY id DESC", (task_id,)
        ).fetchall()
        return [get_plan(r["id"]) for r in rows]
    finally:
        conn.close()


def toggle_step(step_id: int, done: bool) -> dict | None:
    conn = get_connection()
    try:
        cur = conn.execute(
            "UPDATE plan_steps SET done = ? WHERE id = ?", (1 if done else 0, step_id)
        )
        conn.commit()
        if cur.rowcount == 0:
            return None
        row = conn.execute("SELECT * FROM plan_steps WHERE id = ?", (step_id,)).fetchone()
        return dict(row)
    finally:
        conn.close()
