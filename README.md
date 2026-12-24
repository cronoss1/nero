# NERO

Assistente pessoal inteligente para Windows. Tarefas, planejamento com IA,
chat e controle de distrações — tudo local, via OpenCode, sem chaves novas.

## Fase 1 — concluída ✅

A Fase 1 é o sistema **completo em 1 terminal**: um comando abre o menu
interativo e todas as funções já funcionam, sem precisar da janela
do Electron.

### Como usar

```powershell
cd "C:\Users\Cronoss\Documents\Projeto Nero"
.\.venv\Scripts\python.exe nero.py
```

O `nero.py` pede permissão de administrador (UAC), sobe o OpenCode e o
backend se preciso e mostra o menu:

```
=== NERO (terminal) ===
1. Ver tarefas   2. Criar tarefa   3. Concluir tarefa
4. Planejar tarefa   5. Conversar com o NERO
6. Distrações   0. Sair
```

- **1** — ver tarefas · **2** — criar (título, prioridade, prazo)
- **3** — concluir pelo ID · **4** — planejar (gera etapas com IA)
- **5** — conversar com o NERO · **6** — distrações (adicionar, remover,
  ativar/desativar sites e programas) · **0** — sair

### Como as distrações funcionam

- **Sites**: gravados no arquivo `hosts` do Windows (redireciona para
  `127.0.0.1`) e o DNS é limpo com `ipconfig /flushdns`.
- **Programas**: regra do **Windows Firewall** bloqueia a internet do
  programa, e um vigia encerra o processo se ele abrir.
- Para remover, use a opção **6 → 2** (remover) ou **6 → 3**
  (ativar/desativar). Ao reiniciar, os bloqueios ativos são reaplicados.

### Só os serviços (sem menu)

```powershell
.\.venv\Scripts\python.exe start.py
```

Backend em `http://127.0.0.1:8765` — confira com `GET /health`.

## Instalação (primeira vez)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn httpx psutil mss pyttsx3 pytest python-multipart
```

Requisitos: Windows 11, Python 3.15, Node 26, Git 2.56 e OpenCode
(`opencode --version`).

## Testes

```powershell
PYTHONPATH=. .\.venv\Scripts\python.exe -m pytest tests/ -q
.\.venv\Scripts\python.exe testar_funcoes.py
```

## Estrutura

- `nero.py` — menu interativo no terminal (Fase 1)
- `start.py` — sobe OpenCode + backend em 1 terminal
- `backend/` — FastAPI (API, serviços de IA, planner, voz, visão, bloqueador)
- `database/` — SQLite, migrations e repositórios
- `src/` — Electron + React (main, preload, renderer)
- `Docs/` — documento base, guia de construção e tutoriais
- `PROGRESSO.md` — plano em 3 fases e estado atual

## Fases

1. **Fase 1** — sistema completo em 1 terminal ✅ (concluída)
2. **Fase 2** — interface simples completa
3. **Fase 3** — interface final bonita, com todas as funções
