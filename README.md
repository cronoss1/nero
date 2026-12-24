# NERO

Assistente pessoal inteligente para Windows. Tarefas, planejamento com IA,
chat e controle de distrações — tudo local, via OpenCode, sem chaves novas.

## Como rodar (1 terminal)

```powershell
# 1. Instalar dependências (uma vez)
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn httpx psutil mss pyttsx3 pytest python-multipart

# 2. Subir tudo (OpenCode + backend)
.\.venv\Scripts\python.exe start.py
```

Backend em `http://127.0.0.1:8765` — confira com `GET /health`.

## Interface (desenvolvimento)

```powershell
npm install
npm run dev:renderer   # Vite em http://localhost:5173
npm run dev:main       # Electron
```

## Testes

```powershell
PYTHONPATH=. .\.venv\Scripts\python.exe -m pytest tests/ -q
```

## Estrutura

- `backend/` — FastAPI (API, serviços de IA, planner, voz, visão, bloqueador)
- `database/` — SQLite, migrations e repositórios
- `src/` — Electron + React (main, preload, renderer)
- `Docs/` — documento base e guia de construção
- `PROGRESSO.md` — plano em 3 fases e estado atual

## Fases

1. **Fase 1** — sistema completo em 1 terminal (concluída)
2. **Fase 2** — interface simples completa
3. **Fase 3** — interface final bonita, com todas as funções
