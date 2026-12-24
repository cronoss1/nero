"""Repositório de tarefas: acesso direto ao SQLite.

Funções puras de banco, sem regra de negócio. A validação fica no serviço.
"""

from datetime import datetime, timezone

from database.db import get_connection

PRIORITIES = ("urgente", "alta", "media", "baixa")
STATUSES = (
    "pendente",
    "em_progresso",
    "concluida_com_contorno",
    "concluida",
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _row_to_dict(row) -> dict:
    return dict(row)


def create(title: str, description: str = "", priority: str = "media",
           start_date: str | None = None, due_date: str | None = None) -> dict:
    conn = get_connection()
    try:
        now = _now()
        cur = conn.execute(
            "INSERT INTO tasks (title, description, priority, start_date, due_date, "
            "created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (title, description, priority, start_date, due_date, now, now),
        )
        conn.commit()
        return get_by_id(cur.lastrowid)
    finally:
        conn.close()


def get_by_id(task_id: int) -> dict | None:
    conn = get_connection()
    try:
        row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return _row_to_dict(row) if row else None
    finally:
        conn.close()


def list_all(status: str | None = None, priority: str | None = None) -> list[dict]:
    query = "SELECT * FROM tasks"
    conditions, params = [], []
    if status:
        conditions.append("status = ?")
        params.append(status)
    if priority:
        conditions.append("priority = ?")
        params.append(priority)
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY CASE priority WHEN 'urgente' THEN 0 WHEN 'alta' THEN 1 "
    query += "WHEN 'media' THEN 2 ELSE 3 END, due_date IS NULL, due_date, created_at"
    conn = get_connection()
    try:
        return [_row_to_dict(r) for r in conn.execute(query, params).fetchall()]
    finally:
        conn.close()


def update(task_id: int, **fields) -> dict | None:
    allowed = {"title", "description", "priority", "status", "start_date", "due_date"}
    changes = {k: v for k, v in fields.items() if k in allowed and v is not None}
    if not changes:
        return get_by_id(task_id)
    changes["updated_at"] = _now()
    set_clause = ", ".join(f"{k} = ?" for k in changes)
    conn = get_connection()
    try:
        cur = conn.execute(
            f"UPDATE tasks SET {set_clause} WHERE id = ?",
            (*changes.values(), task_id),
        )
        conn.commit()
        if cur.rowcount == 0:
            return None
        return get_by_id(task_id)
    finally:
        conn.close()


def delete(task_id: int) -> bool:
    conn = get_connection()
    try:
        cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def log_audit(entity: str, action: str, details: str = "") -> None:
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO audit_log (entity, action, details, created_at) VALUES (?, ?, ?, ?)",
            (entity, action, details, _now()),
        )
        conn.commit()
    finally:
        conn.close()
