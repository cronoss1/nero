"""Entrada do backend NERO.

Inicia o servidor FastAPI em 127.0.0.1:8765. O Electron sobe este
processo ao abrir e encerra ao fechar. Pode ser rodado sozinho com:

    python -m backend.main
"""

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api import chat, distractions, home, planner, settings, tasks, vision, voice
from database.db import apply_migrations

app = FastAPI(title="NERO Backend", version="0.1.0")

# O renderer (Vite/Electron) chama a API de outra origem (localhost:5173/5174).
# Sem isso, o navegador envia OPTIONS (preflight) e o FastAPI responde 405,
# fazendo o fetch falhar com "Failed to fetch" em todas as abas.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "file://",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    apply_migrations()
    from backend.services.blocker import service as blocker

    blocker.start_watcher()
    blocker.apply_all_active()


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(tasks.router)
app.include_router(home.router)
app.include_router(chat.router)
app.include_router(planner.router)
app.include_router(settings.router)
app.include_router(distractions.router)
app.include_router(voice.router)
app.include_router(vision.router)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8765)
