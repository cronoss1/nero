"""Rotas do planejador."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.planner import service

router = APIRouter(prefix="/api/v1/planner", tags=["planner"])


class GenerateIn(BaseModel):
    model: str | None = None


@router.post("/tasks/{task_id}/generate", status_code=201)
def generate(task_id: int, body: GenerateIn | None = None):
    try:
        return service.generate_plan(task_id, model=(body or GenerateIn()).model)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Erro no OpenCode: {exc}")


@router.get("/tasks/{task_id}")
def list_plans(task_id: int):
    return service.list_plans_for_task(task_id)


@router.get("/plans/{plan_id}")
def get_plan(plan_id: int):
    plan = service.get_plan(plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Planejamento não encontrado.")
    return plan


@router.put("/steps/{step_id}")
def toggle_step(step_id: int, done: bool = True):
    step = service.toggle_step(step_id, done)
    if not step:
        raise HTTPException(status_code=404, detail="Etapa não encontrada.")
    return step
