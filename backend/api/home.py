"""Rotas da Home: resumo do dia e recomendação."""

from fastapi import APIRouter

from backend.services.tasks import service
from database.repositories import tasks as repo

router = APIRouter(prefix="/api/v1/home", tags=["home"])


@router.get("/summary")
def summary():
    tasks = repo.list_all()
    pending = [t for t in tasks if t["status"] == "pendente"]
    in_progress = [t for t in tasks if t["status"] == "em_progresso"]
    overdue = [t for t in tasks if service.is_overdue(t)]
    urgent = [t for t in tasks if t["priority"] == "urgente"
              and t["status"] not in ("concluida", "concluida_com_contorno")]
    return {
        "pending": pending,
        "in_progress": in_progress,
        "overdue": overdue,
        "urgent": urgent,
        "recommended": service.recommend_task(),
        "counts": {
            "pending": len(pending),
            "in_progress": len(in_progress),
            "overdue": len(overdue),
            "total": len(tasks),
        },
    }
