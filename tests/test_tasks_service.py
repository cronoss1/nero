"""Testes das regras de negócio de tarefas."""

from backend.services.tasks import service


def test_is_overdue_past_due():
    assert service.is_overdue(
        {"status": "pendente", "due_date": "2000-01-01"}
    ) is True


def test_is_overdue_completed():
    assert service.is_overdue(
        {"status": "concluida", "due_date": "2000-01-01"}
    ) is False


def test_is_overdue_no_due_date():
    assert service.is_overdue({"status": "pendente", "due_date": None}) is False


def test_create_task_empty_title():
    try:
        service.create_task({"title": "  "})
    except ValueError:
        return
    raise AssertionError("Deveria ter lançado ValueError")
