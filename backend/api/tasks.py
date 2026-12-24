"""Rotas HTTP de tarefas."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.tasks import service

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])


class TaskIn(BaseModel):
    title: str
    description: str = ""
    priority: str = "media"
    start_date: str | None = None
    due_date: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: str | None = None
    status: str | None = None
    start_date: str | None = None
    due_date: str | None = None


@router.get("")
def list_tasks(status: str | None = None, priority: str | None = None):
    return service.list_tasks(status=status, priority=priority)


@router.post("", status_code=201)
def create_task(body: TaskIn):
    try:
        return service.create_task(body.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.get("/{task_id}")
def get_task(task_id: int):
    task = service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    return task


@router.put("/{task_id}")
def update_task(task_id: int, body: TaskUpdate):
    try:
        task = service.update_task(task_id, body.model_dump(exclude_unset=True))
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int):
    if not service.delete_task(task_id):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")
