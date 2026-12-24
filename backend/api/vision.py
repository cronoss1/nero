"""Rotas de visão: captura de tela sob autorização do usuário."""

import os
import tempfile

from fastapi import APIRouter, HTTPException

from backend.services.vision import capture

router = APIRouter(prefix="/api/v1/vision", tags=["vision"])


@router.post("/capture")
def capture_screen():
    try:
        path = capture.capture_screen()
    except ImportError as exc:
        raise HTTPException(status_code=503, detail=f"Captura indisponível: {exc}")
    return {"path": path, "size": os.path.getsize(path)}


@router.delete("/capture/{filename}", status_code=204)
def delete_capture(filename: str):
    if os.path.basename(filename) != filename:
        raise HTTPException(status_code=400, detail="Nome inválido.")
    capture.delete_capture(os.path.join(tempfile.gettempdir(), filename))
