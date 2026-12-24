"""Rotas do chat: conversas e mensagens."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.ai import brain

router = APIRouter(prefix="/api/v1/chat", tags=["chat"])


class MessageIn(BaseModel):
    content: str
    selected_task_id: int | None = None
    model: str | None = None


@router.post("/conversations", status_code=201)
def create_conversation():
    return brain.create_conversation()


@router.post("/conversations/{conversation_id}/messages")
def send_message(conversation_id: int, body: MessageIn):
    if not body.content.strip():
        raise HTTPException(status_code=422, detail="Mensagem vazia.")
    try:
        answer = brain.ask(
            conversation_id,
            body.content,
            selected_task_id=body.selected_task_id,
            model=body.model,
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Erro no OpenCode: {exc}")
    return {"conversation_id": conversation_id, "answer": answer}
