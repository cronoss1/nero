"""Voz: transcrição (fala → texto) e síntese (texto → fala), tudo local.

Transcrição: faster-whisper (modelo pequeno, offline).
Síntese: pyttsx3 com as vozes já instaladas no Windows (offline).
Nenhuma conta, nenhuma chave, nenhuma internet.
"""

import os
import tempfile
import wave


def transcribe_audio(path: str, model_size: str = "base") -> str:
    """Transcreve um arquivo de áudio (wav) para texto."""
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _info = model.transcribe(path, language="pt")
    return "".join(segment.text for segment in segments).strip()


def speak(text: str, voice: str | None = None) -> None:
    """Fala o texto usando a voz do Windows (pyttsx3)."""
    import pyttsx3

    engine = pyttsx3.init()
    if voice:
        for v in engine.getProperty("voices"):
            if voice.lower() in v.name.lower():
                engine.setProperty("voice", v.id)
                break
    engine.say(text)
    engine.runAndWait()


def record_and_transcribe(seconds: int = 5) -> str:
    """Grava `seconds` segundos do microfone e transcreve (usa sounddevice)."""
    import numpy as np
    import sounddevice as sd

    sample_rate = 16000
    audio = sd.rec(int(seconds * sample_rate), samplerate=sample_rate,
                   channels=1, dtype="int16")
    sd.wait()
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        with wave.open(tmp.name, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(audio.tobytes())
        return transcribe_audio(tmp.name)
