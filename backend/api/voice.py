"""Rotas de voz: transcrever áudio (wav) e falar texto."""

import os
import tempfile

from fastapi import APIRouter, File, HTTPException, UploadFile
from pydantic import BaseModel

from backend.services.voice import service as voice

router = APIRouter(prefix="/api/v1/voice", tags=["voice"])


class SpeakIn(BaseModel):
    text: str
    voice: str | None = None


@router.post("/transcribe")
async def transcribe(file: UploadFile):
    if not file.filename or not file.filename.lower().endswith(".wav"):
        raise HTTPException(status_code=422, detail="Envie um arquivo .wav.")
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(await file.read())
        path = tmp.name
    try:
        return {"text": voice.transcribe_audio(path)}
    except ImportError as exc:
        raise HTTPException(status_code=503, detail=f"Voz indisponível: {exc}")
    finally:
        os.remove(path)


@router.post("/speak")
def speak(body: SpeakIn):
    if not body.text.strip():
        raise HTTPException(status_code=422, detail="Texto vazio.")
    try:
        voice.speak(body.text, voice=body.voice)
    except ImportError as exc:
        raise HTTPException(status_code=503, detail=f"Voz indisponível: {exc}")
    return {"ok": True}
