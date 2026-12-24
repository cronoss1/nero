"""Serviço de tarefas: validação e regras de negócio.

Recebe dados da API, valida e chama o repositório. Nunca acessa o banco
diretamente e nunca chama a IA: isso fica com o cérebro.
"""

from datetime import date

from database.repositories import tasks as repo


def create_task(data: dict) -> dict:
    title = (data.get("title") or "").strip()
    if not title:
        raise ValueError("O título da tarefa é obrigatório.")
    priority = data.get("priority", "media")
    if priority not in repo.PRIORITIES:
        raise ValueError(f"Prioridade inválida: {priority}")
    task = repo.create(
        title=title,
        description=(data.get("description") or "").strip(),
        priority=priority,
        start_date=data.get("start_date"),
        due_date=data.get("due_date"),
    )
    repo.log_audit("task", "created", title)
    return task


def update_task(task_id: int, data: dict) -> dict | None:
    if "priority" in data and data["priority"] not in repo.PRIORITIES:
        raise ValueError(f"Prioridade inválida: {data['priority']}")
    if "status" in data and data["status"] not in repo.STATUSES:
        raise ValueError(f"Status inválido: {data['status']}")
    if "title" in data and not (data["title"] or "").strip():
        raise ValueError("O título da tarefa não pode ficar vazio.")
    task = repo.update(task_id, **data)
    if task:
        repo.log_audit("task", "updated", task["title"])
    return task


def delete_task(task_id: int) -> bool:
    existing = repo.get_by_id(task_id)
    if not existing:
        return False
    repo.delete(task_id)
    repo.log_audit("task", "deleted", existing["title"])
    return True


def list_tasks(status: str | None = None, priority: str | None = None) -> list[dict]:
    return repo.list_all(status=status, priority=priority)


def get_task(task_id: int) -> dict | None:
    return repo.get_by_id(task_id)


def is_overdue(task: dict) -> bool:
    """Tarefa atrasada: tem prazo vencido e ainda não está concluída."""
    if task["status"] in ("concluida", "concluida_com_contorno"):
        return False
    if not task.get("due_date"):
        return False
    try:
        return date.fromisoformat(task["due_date"]) < date.today()
    except ValueError:
        return False


def recommend_task() -> dict | None:
    """Recomenda a tarefa mais importante: pendente/em progresso, maior
    prioridade e prazo mais próximo. Sem IA: regra simples e previsível."""
    candidates = [
        t for t in repo.list_all()
        if t["status"] in ("pendente", "em_progresso")
    ]
    if not candidates:
        return None
    order = {p: i for i, p in enumerate(repo.PRIORITIES)}
    candidates.sort(key=lambda t: (order[t["priority"]], t.get("due_date") or "9999-12-31"))
    return candidates[0]
