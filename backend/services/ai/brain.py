"""Cérebro principal do NERO.

Interpreta a solicitação, monta o contexto (tarefa selecionada,
etapas, fatos e últimas mensagens) e escolhe a ferramenta. A IA não
acessa o banco diretamente: tudo passa pelas ferramentas.
"""

from database.db import get_connection
from backend.services.ai.opencode import OpenCodeProvider
from backend.services.tasks import service as tasks_service

SYSTEM_PROMPT = (
    "Você é o NERO, um assistente pessoal inteligente. Responda em português "
    "do Brasil, de forma clara e direta. Use o contexto fornecido para ajudar "
    "o usuário com as tarefas dele. Não invente tarefas que não existam."
)


def _context_block(selected_task_id: int | None) -> str:
    lines = []
    if selected_task_id:
        task = tasks_service.get_task(selected_task_id)
        if task:
            lines.append(f"Tarefa selecionada: {task['title']} "
                         f"(status: {task['status']}, prioridade: {task['priority']}).")
            if task.get("description"):
                lines.append(f"Descrição: {task['description']}")
    recommended = tasks_service.recommend_task()
    if recommended:
        lines.append(f"Tarefa recomendada agora: {recommended['title']}.")
    return "\n".join(lines)


def _recent_messages(conversation_id: int, limit: int = 20) -> list[dict]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT role, content FROM messages WHERE conversation_id = ? "
            "ORDER BY id DESC LIMIT ?",
            (conversation_id, limit),
        ).fetchall()
    finally:
        conn.close()
    return [{"role": r["role"], "content": r["content"]} for r in reversed(rows)]


def _save_message(conversation_id: int, role: str, content: str) -> None:
    from datetime import datetime, timezone

    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO messages (conversation_id, role, content, created_at) "
            "VALUES (?, ?, ?, ?)",
            (conversation_id, role, content, datetime.now(timezone.utc).isoformat()),
        )
        conn.commit()
    finally:
        conn.close()


def create_conversation(title: str = "Nova conversa", task_id: int | None = None) -> dict:
    from datetime import datetime, timezone

    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO conversations (title, created_at, task_id) VALUES (?, ?, ?)",
            (title, datetime.now(timezone.utc).isoformat(), task_id),
        )
        conn.commit()
        return {"id": cur.lastrowid, "title": title, "task_id": task_id}
    finally:
        conn.close()


def list_conversations(task_id: int | None = None) -> list[dict]:
    """Histórico de conversas, mais recentes primeiro."""
    conn = get_connection()
    try:
        query = (
            "SELECT c.id, c.title, c.task_id, c.created_at, "
            "(SELECT COUNT(*) FROM messages m WHERE m.conversation_id = c.id) AS message_count "
            "FROM conversations c"
        )
        params: tuple = ()
        if task_id is not None:
            query += " WHERE c.task_id = ?"
            params = (task_id,)
        query += " ORDER BY c.id DESC"
        return [dict(r) for r in conn.execute(query, params).fetchall()]
    finally:
        conn.close()


def get_messages(conversation_id: int) -> list[dict] | None:
    conn = get_connection()
    try:
        if not conn.execute(
            "SELECT 1 FROM conversations WHERE id = ?", (conversation_id,)
        ).fetchone():
            return None
        rows = conn.execute(
            "SELECT id, role, content, created_at FROM messages "
            "WHERE conversation_id = ? ORDER BY id",
            (conversation_id,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def delete_conversation(conversation_id: int) -> bool:
    conn = get_connection()
    try:
        conn.execute("DELETE FROM messages WHERE conversation_id = ?", (conversation_id,))
        cur = conn.execute("DELETE FROM conversations WHERE id = ?", (conversation_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        conn.close()


def ask(conversation_id: int, user_text: str, selected_task_id: int | None = None,
        model: str | None = None) -> str:
    """Responde uma mensagem do usuário usando o contexto do app."""
    if selected_task_id:
        conn = get_connection()
        try:
            conn.execute(
                "UPDATE conversations SET task_id = ? WHERE id = ?",
                (selected_task_id, conversation_id),
            )
            conn.commit()
        finally:
            conn.close()
    _save_message(conversation_id, "user", user_text)
    history = _recent_messages(conversation_id)
    if not selected_task_id:
        conn = get_connection()
        try:
            row = conn.execute(
                "SELECT task_id FROM conversations WHERE id = ?", (conversation_id,)
            ).fetchone()
            selected_task_id = row["task_id"] if row else None
        finally:
            conn.close()
    context = _context_block(selected_task_id)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    if context:
        messages.append({"role": "system", "content": f"Contexto atual:\n{context}"})
    messages.extend(history)
    provider = OpenCodeProvider()
    answer = provider.chat(messages, model=model)
    _save_message(conversation_id, "assistant", answer)
    return answer
