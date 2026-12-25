# PROGRESSO — Fase 2 (somente esta fase)

**Atualizado em:** 24/12/2026
**Status:** Concluída — as 6 abas funcionam com o backend (conferido em 24/12/2026)
**Documentação da fase:** `Docs/05-FASE-2.md`
**Versão atual do sistema:** 0.1 — Fase 1 concluída (menu no terminal)
**Regra de custo:** zero além das assinaturas de IA já pagas (só OpenCode, voz local)

> Este arquivo guarda **só a Fase 2**. O `PROGRESSO.md` (raiz) continua
> sendo o plano geral das 3 fases. Ao terminar a Fase 2, marque a
> Fase 2 como concluída no `PROGRESSO.md` e neste arquivo.

---

## Plano da Fase 2

- [x] 1. Base da API no frontend (`client.ts`: chat, planejador, distrações, configurações) — conferido com `vite build`
- [x] 2. Página Planejador (gerar plano, ver etapas, marcar/desmarcar) — conferido com `vite build`
- [x] 3. Página NERO (chat, nova conversa, erro 502 tratado) — conferido com `vite build`
- [x] 4. Página Distrações (cadastrar, ativar/desativar, remover — como administrador) — conferido com `vite build`
- [x] 5. Página Configurações (status do OpenCode, modelo, salvar e recarregar) — conferido com `vite build`
- [x] 6. `main.ts` (Python do `.venv`, remover `backendPath`) e `preload.ts` (handler `nero:ping`) — conferido com `tsc`
- [x] 7. Ajustes de base: Home (atualizar/tentar de novo) e Tarefas (confirmar ao excluir) — conferido com `vite build` e `tsc`
- [x] 8. Conferência final: `pytest` (11 testes), `npm run build`, 6 abas conferidas, commit e push

## O que já existe (base da Fase 2 — conferido em 24/12/2026)

- [x] Backend pronto: `/health`, tarefas, home, chat, planejador, distrações, configurações, voz e visão (`backend/main.py`)
- [x] Home e Tarefas prontas na interface (`src/renderer/pages/Home.tsx`, `Tarefas.tsx`)
- [x] `client.ts` com tarefas e home (`src/renderer/api/client.ts`)
- [x] 11 testes `pytest` passando (Fase 1)
- [x] Documentação da Fase 2 em `Docs/05-FASE-2.md`

## O que falta (resumo)

- [ ] `client.ts` sem chat, planejador, distrações e configurações
- [ ] Páginas placeholder: Planejador, NERO, Distrações, Configurações
- [ ] `main.ts` usando `"python"` solto e `backendPath` não usada
- [ ] `preload.ts` expondo `ping` sem handler no `main.ts`

## Decisões da Fase 2

- Interface simples: sem visual novo, sem avatar, sem notificações (Fase 3).
- Backend não muda, salvo bug confirmado com `curl`/`pytest`.
- Voz por microfone (`faster-whisper`) é opcional: só entra se a etapa do
  chat estiver pronta. `pyttsx3` (falar resposta) também é opcional.
- Distrações exigem administrador (arquivo `hosts` + Firewall).

## Conferências feitas

- [x] 24/12/2026 — Estado de partida conferido: rotas, páginas, `main.ts`,
      `preload.ts` e `client.ts` lidos e comparados com o `PROGRESSO.md`.
- [x] 24/12/2026 — `pytest`: 11 passed. Backend no ar: `/health`, `/home/summary`,
      `/distractions`, `/settings` e criar conversa responderam.
- [x] 24/12/2026 — OpenCode conectado: gerar plano para a tarefa 15 criou
      etapas reais; chat respondeu "OK"; marcar/desmarcar etapa funcionou.
- [x] 24/12/2026 — `npm run build`: `tsc` + `vite build` passaram e o
      `electron-builder` gerou `release/win-unpacked/NERO.exe` (a assinatura
      do instalador falhou como na Fase 1 — falta de privilégio de link
      simbólico; o app funciona sem assinatura).

## Correções após o primeiro teste (25/12/2026)

- [x] CORS: `backend/main.py` sem `CORSMiddleware` — preflight `OPTIONS` dava 405 e o fetch falhava.
- [x] Chat sem histórico: ao abrir a aba, criava conversa nova e nunca carregava as salvas.
      Agora há `GET /chat/conversations`, `GET .../messages` e `DELETE .../{id}`,
      migration `002_conversations_task.sql` (conversa vinculada à tarefa) e
      lista de histórico na aba NERO, com filtro por tarefa e botão Apagar.
- [x] Distrações sem administrador: `main.ts` agora relança o app como administrador (UAC).
- [x] Tarefas: campo de nova tarefa com foco automático ao abrir a aba.

## Erros encontrados

| Data | Etapa | O que tentou | Erro |
|---|---|---|---|
| — | — | — | Nenhum ainda |

## Como retomar

1. Ler este arquivo e `Docs/05-FASE-2.md` (seção 6, passo a passo).
2. Conferir o que a etapa atual **já existe** antes de recomeçar.
3. Fazer só a próxima etapa, conferir com o comando indicado e marcar `[x]`
   na mesma resposta em que começar a seguinte.
