"""Rotas do chat: conversas e mensagens."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.ai import brain

router = APIRouter(prefix="/api/v1/chat", tags=["chat"])


class MessageIn(BaseModel):
    content: str
    selected_task_id: int | None = None
    model: str | None = None


class ConversationIn(BaseModel):
    title: str = "Nova conversa"
    task_id: int | None = None


@router.get("/conversations")
def list_conversations(task_id: int | None = None):
    return brain.list_conversations(task_id=task_id)


@router.post("/conversations", status_code=201)
def create_conversation(body: ConversationIn | None = None):
    body = body or ConversationIn()
    return brain.create_conversation(title=body.title, task_id=body.task_id)


@router.get("/conversations/{conversation_id}/messages")
def get_messages(conversation_id: int):
    messages = brain.get_messages(conversation_id)
    if messages is None:
        raise HTTPException(status_code=404, detail="Conversa não encontrada.")
    return messages


@router.delete("/conversations/{conversation_id}", status_code=204)
def delete_conversation(conversation_id: int):
    if not brain.delete_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversa não encontrada.")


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
