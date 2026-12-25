# PROGRESSO — NERO

**Atualizado em:** 24/12/2026
**Versão atual do sistema:** 0.1 — Fase 1 concluída (menu no terminal, tarefas, chat, planejador e distrações funcionando)
**Regra de custo:** zero além das assinaturas de IA já pagas (tudo via OpenCode, voz local)

---

## Plano em 3 fases

### Fase 1 — Sistema completo em 1 terminal (atual)
Um único comando sobe tudo (backend + OpenCode) e todas as funções
respondem por API, sem precisar abrir a janela do Electron.

- [x] 1.1 Plano em 3 fases registrado neste arquivo
- [x] 1.2 OpenCode sobe na porta 4096 e responde `/model` (autenticação Basic `opencode:<senha>` de `~/.config/opencode/service.json`; API v2 em `/api/...`, resposta do assistente em `content[].text` com `finish == "stop"`)
- [x] 1.3 Rotas de chat, planejador, distrações, voz e visão ligadas e testadas via `curl`/`TestClient` (chat responde, planejador gera 6 etapas, captura de tela funciona)
- [x] 1.4 Comando único em 1 terminal (`start.py`): sobe OpenCode (se preciso) + backend em 8765; conferido com `/health` e `/home/summary`
- [x] 1.5 Testes automatizados `pytest` no backend (11 testes passando: API de tarefas, home e regras de negócio)
- [x] 1.6 `.gitignore`, `README.md`, `git init` e primeiro push no GitHub (`cronoss1/nero`, commit `49b1dee`)
- [x] 1.7 Tutorial completo de teste da Fase 1 em `Docs/03-TUTORIAL-FASE-1.md`
- [x] 1.8 Menu interativo no terminal (`nero.py`): tarefas, planejar, chat e distrações, sobe serviços se preciso
- [x] 1.9 Distrações corrigidas: sites via `hosts` (com `flushdns`), programas via Windows Firewall + vigia, remoção e ativar/desativar no menu; `nero.py` se auto-eleva como administrador
- [x] 1.10 Documentação atualizada (README, tutoriais e guia do usuário) e push no GitHub

### Fase 2 — Interface simples completa
Documentação: `Docs/05-FASE-2.md` · Progresso só desta fase: `PROGRESSO-FASE-2.md`
- [ ] 2.1 Páginas `Planejador`, `Nero` (chat), `Distrações` e `Configurações` implementadas
- [ ] 2.2 `main.ts`: usar o Python do `.venv` e remover variável `backendPath` não usada
- [ ] 2.3 `preload.ts`: usar o `ping` ou remover a ponte não usada
- [ ] 2.4 Conferir as 6 abas funcionando com o backend

### Fase 3 — Interface final, bonita e completa
- [ ] 3.1 Visual refeito (tema, layout, componentes)
- [ ] 3.2 Avatar flutuante, notificações e backup automático do `nero.db`
- [ ] 3.3 Build final assinado e conferido em pasta limpa

---

## 1. O que foi feito

### 1.1. Documentação (concluída)

- [x] Análise do projeto existente (pasta `Docs/` com 4 arquivos).
- [x] `Docs/01-DOCUMENTO-COMPLETO.md` (v3.0, 367 linhas): decisões consolidadas, arquitetura, banco, interface, serviços e sugestão para cada item faltante.
- [x] `Docs/02-COMO-CONSTRUIR.md` (v2.0, 290 linhas): guia passo a passo da v0.1 à v1.0.
- [x] Regra de custo zero aplicada nos dois documentos: só OpenCode + modelos locais, sem API nova, sem chave nova, sem pagamento extra.

### 1.2. Ambiente e estrutura (concluída)

- [x] Python 3.15.3, Node 26.15.0, npm 11.21.3, Git 2.56.1 verificados.
- [x] Ambiente virtual `.venv` criado com: fastapi, uvicorn, httpx, psutil, mss, pyttsx3, pytest.
- [x] Estrutura de pastas criada: `src/main`, `src/renderer` (pages, components, api, styles), `src/shared`, `backend` (api, core, services), `database` (migrations, repositories), `tests`.
- [x] `package.json`, `tsconfig.json`, `tsconfig.main.json`, `vite.config.ts`, `electron-builder.yml`, `index.html` criados.
- [x] Dependências do Node instaladas (React, Electron 31.7.7, Vite, TypeScript).

### 1.3. Backend Python (concluída)

- [x] `database/db.py`: conexão SQLite, criação de `data/nero.db` e aplicação de migrations em ordem.
- [x] `database/migrations/001_tasks.sql`: tabelas `tasks`, `plans`, `plan_steps`, `conversations`, `messages`, `settings`, `distractions`, `block_sessions`, `audit_log`, `facts`.
- [x] `database/repositories/tasks.py`: criar, buscar, listar, atualizar, excluir e registrar auditoria.
- [x] `backend/services/tasks/service.py`: validação, atrasos, recomendação de tarefa.
- [x] `backend/api/tasks.py`: `GET/POST /api/v1/tasks`, `GET/PUT/DELETE /api/v1/tasks/{id}`.
- [x] `backend/api/home.py`: `GET /api/v1/home/summary` (pendentes, em andamento, atrasadas, urgentes, recomendada).
- [x] `backend/main.py`: servidor FastAPI em `127.0.0.1:8765` com rota `/health`.
- [x] **Conferido:** criar, atualizar, excluir e recomendar tarefas funcionam; `/health` e `/home/summary` respondem.

### 1.4. Frontend Electron + React (concluída)

- [x] `src/main/main.ts`: janela principal, bandeja do Windows, início/encerramento do backend Python.
- [x] `src/main/preload.ts`: ponte segura entre Electron e interface.
- [x] `src/renderer/App.tsx`: menu lateral fixo com as 6 abas (Home, Tarefas, Planejador, Distrações, NERO, Configurações).
- [x] `src/renderer/api/client.ts`: chamadas à API do backend.
- [x] `src/renderer/pages/Home.tsx`: resumo do dia e tarefa recomendada.
- [x] `src/renderer/pages/Tarefas.tsx`: criar, listar, mudar status e excluir tarefas.
- [x] `src/renderer/pages/Planejador.tsx`, `Distracoes.tsx`, `Nero.tsx`, `Configuracoes.tsx`: páginas placeholder com o que virá em cada versão.
- [x] `src/renderer/components/TaskCard.tsx` e `src/renderer/styles/app.css`: cartão de tarefa e tema escuro.
- [x] **Conferido:** TypeScript compila, Vite gera `dist/renderer`, Electron abre a janela e o backend responde.

### 1.5. Serviços de IA e recursos (código criado, integração pendente)

- [x] `backend/services/ai/provider.py`: interface `AIProvider` (`list_models`, `chat`, `test_connection`).
- [x] `backend/services/ai/opencode.py`: conector OpenCode via API local (`127.0.0.1:4096`).
- [x] `backend/services/ai/brain.py`: cérebro principal com contexto (tarefa selecionada, recomendação, histórico).
- [x] `backend/services/planner/service.py`: gera etapas com IA e salva em `plans`/`plan_steps`.
- [x] `backend/services/voice/service.py`: transcrição local (`faster-whisper`) e síntese (`pyttsx3`).
- [x] `backend/services/vision/capture.py`: captura de tela com `mss`.
- [x] `backend/services/blocker/service.py`: bloqueio de sites via `hosts`, programas via processos, sessões e recuperação.
- [x] `backend/api/chat.py`, `planner.py`, `settings.py`: rotas ligadas no `main.py`.
- [ ] **Pendente:** testar o chat e o planejador com o OpenCode rodando (ver Fase 1.2).

### 1.6. Empacotamento (concluída, com ressalva)

- [x] `npm run build` gera `dist/main`, `dist/renderer` e `release/win-unpacked/NERO.exe`.
- [x] Instalador NSIS gerado: `release/NERO Setup 0.1.0.exe`.
- [ ] **Ressalva:** a assinatura do instalador falhou por falta de privilégio de link simbólico no Windows. O app funciona sem assinatura; para assinar, rodar o build como administrador ou ativar "Permitir desenvolvedores" nas configurações do Windows.

---

## 2. Estado atual dos processos

- Backend Python: rodando em `127.0.0.1:8765` (conferido: `/health` responde).
- OpenCode: parado (precisa de `opencode serve --port 4096 --service`).
- Banco: `data/nero.db` criado, com 1 tarefa de teste ("Tarefa de teste", prioridade alta, prazo 2026-12-25).
- Git: configurado (Kauã Lopes / cronoss1), mas o projeto ainda não é um repositório.
- `gh` (GitHub CLI): não instalado.

## 3. Decisões tomadas sem confirmação

- Comunicação Electron ↔ Python: HTTP local (FastAPI) em vez de `child_process`.
- Voz: `pyttsx3` (offline) em vez de `edge-tts` (online, grátis).
- Bloqueador de sites: arquivo `hosts` em vez de firewall do Windows.
- Sem ORM: `sqlite3` da biblioteca padrão do Python.
- Instalador sem assinatura (ver 1.6).

## 4. Como rodar agora

```powershell
# Terminal 1: backend
.\.venv\Scripts\python.exe -m backend.main

# Terminal 2: interface (desenvolvimento)
npm.cmd run dev:renderer

# Ou o app empacotado:
.\release\win-unpacked\NERO.exe
```
