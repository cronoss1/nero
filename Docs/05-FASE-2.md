# NERO — Fase 2: Interface simples completa

**Versão:** 1.0 — 24/12/2026
**Status:** Planejada, ainda não iniciada
**Base:** Fase 1 concluída (`nero.py` no terminal, backend em `127.0.0.1:8765`,
OpenCode em `127.0.0.1:4096`, 11 testes `pytest` passando)
**Progresso desta fase:** `PROGRESSO-FASE-2.md` (na raiz do projeto)
**Regra de custo:** zero além das assinaturas de IA já pagas — só OpenCode
e voz local. Nenhuma API, chave ou licença nova.

> Como usar: siga as etapas da seção 6, **uma por vez**. Faça os arquivos
> da etapa, confira com o comando indicado e só então comece a próxima.
> Marque cada etapa em `PROGRESSO-FASE-2.md` na mesma resposta em que
> começar a seguinte. Se algo falhar, corrija só o erro e confira de novo.

---

## 1. Objetivo da Fase 2

Transformar as 4 páginas placeholder da interface Electron em páginas
que **funcionam de verdade** contra o backend já pronto da Fase 1, e
deixar o Electron subindo o backend certo (o Python do `.venv`).

Ao fim da Fase 2, o usuário abre o app, usa as **6 abas** (Home, Tarefas,
Planejador, Distrações, NERO e Configurações) e faz tudo que hoje só
faz pelo menu do terminal (`nero.py`) — sem precisar do terminal.

## 2. O que a Fase 2 NÃO é

- **Não é o visual final.** Tema, avatar flutuante, notificações e backup
  automático são da **Fase 3**. Aqui o visual continua o tema escuro
  atual (`src/renderer/styles/app.css`); só entram os estilos novos
  necessários para as páginas funcionarem (chat, lista de etapas, etc.).
- **Não é backend novo.** As rotas já existem e foram testadas na Fase 1.
  Só mexer no backend se alguma página revelar um bug — e aí, primeiro
  confirmar o bug com `curl`/`pytest`, depois corrigir.
- **Não é multiusuário, nuvem nem login.** Um usuário, dados locais em
  `data/nero.db`, como na Fase 1.

## 3. Estado de partida (conferido em 24/12/2026)

| Peça | Estado atual | Arquivo |
|---|---|---|
| Backend FastAPI | Pronto: `/health`, tarefas, home, chat, planejador, distrações, configurações, voz e visão | `backend/main.py` |
| Rotas de tarefas e home | Prontas e testadas | `backend/api/tasks.py`, `backend/api/home.py` |
| Chat (cérebro + contexto) | Pronto: cria conversa, salva mensagens, usa tarefa selecionada | `backend/api/chat.py`, `backend/services/ai/brain.py` |
| Planejador (IA → etapas) | Pronto: gera plano, lista planos, marca etapa | `backend/api/planner.py`, `backend/services/planner/service.py` |
| Distrações (hosts + Firewall) | Pronto: cadastrar, ativar/desativar, remover | `backend/api/distractions.py`, `backend/services/blocker/service.py` |
| Configurações + status OpenCode | Pronto: `GET/PUT /settings`, `GET /settings/opencode/status` | `backend/api/settings.py` |
| Voz e visão | Prontas no backend (opcionais na interface) | `backend/api/voice.py`, `backend/api/vision.py` |
| `client.ts` (API no frontend) | **Só tarefas e home** — falta chat, planejador, distrações e configurações | `src/renderer/api/client.ts` |
| Home e Tarefas | **Prontas** (resumo do dia; criar/listar/mudar status/excluir) | `src/renderer/pages/Home.tsx`, `Tarefas.tsx` |
| Planejador, NERO, Distrações, Configurações | **Placeholder** ("Em breve...") | `src/renderer/pages/*.tsx` |
| `main.ts` | Sobe o backend, mas `backendPath` não é usado e o Python é só `"python"` (pode pegar o Python errado) | `src/main/main.ts` |
| `preload.ts` | Expõe `ping`, mas **nenhum handler** `nero:ping` existe no `main.ts` | `src/main/preload.ts` |
| Testes | 11 `pytest` passando (backend) | `tests/` |

## 4. Escopo — o que será feito

### 4.1. Planejador (`src/renderer/pages/Planejador.tsx`)

- Lista as tarefas (via `api.listTasks`) para escolher uma.
- Botão **"Gerar planejamento"** → `POST /api/v1/planner/tasks/{id}/generate`.
- Mostra o plano gerado: etapas numeradas, com título e instruções.
- Botão **"Ver planos anteriores"** → `GET /api/v1/planner/tasks/{id}`.
- Cada etapa tem **checkbox** → `PUT /api/v1/planner/steps/{step_id}?done=true|false`.
- Barra de progresso simples: `X de Y etapas concluídas`.
- Estados: carregando ("Gerando..."), erro (ex.: `502` = OpenCode parado),
  vazio ("Nenhuma tarefa ainda" / "Nenhum plano para esta tarefa").

### 4.2. NERO — chat (`src/renderer/pages/Nero.tsx`)

- Ao abrir, cria uma conversa nova → `POST /api/v1/chat/conversations`.
- Campo de texto + botão **Enviar** → `POST /api/v1/chat/conversations/{id}/messages`.
- Histórico da conversa na tela (usuário à direita, NERO à esquerda, ou
  lista simples com rótulos — sem inventar visual novo).
- Botão **"Nova conversa"** limpa o histórico e cria outra conversa.
- Seletor opcional de **tarefa selecionada** (envia `selected_task_id`)
  para o cérebro responder com contexto — só se for simples; senão,
  fica para depois e o chat funciona sem ele.
- Botão **"Falar resposta"** (`POST /api/v1/voice/speak`) é **opcional**:
  só entra se a etapa do chat estiver pronta e conferida. Não bloqueia
  o fechamento da fase se a voz local (`pyttsx3`) não estiver instalada.

### 4.3. Distrações (`src/renderer/pages/Distracoes.tsx`)

- Lista sites e programas cadastrados → `GET /api/v1/distractions`.
- Formulário: tipo (`site` ou `programa`) + valor (ex.: `youtube.com` ou
  `steam`) → `POST /api/v1/distractions`.
- Botão **ativar/desativar** por item → `PUT /api/v1/distractions/{id}?active=true|false`.
- Botão **remover** por item → `DELETE /api/v1/distractions/{id}`.
- Aviso na tela: sites usam o arquivo `hosts` e programas o Firewall;
  **o app precisa ser aberto como administrador** (UAC) para aplicar.
  Se a API devolver `503`, mostrar a mensagem do backend sem alarde.

### 4.4. Configurações (`src/renderer/pages/Configuracoes.tsx`)

- Status do OpenCode → `GET /api/v1/settings/opencode/status`:
  mostra "Conectado" / "Desconectado" e a lista de modelos.
- Seletor de **modelo** (salva em `settings` via `PUT /api/v1/settings/model`).
- Campos de configuração simples salvos em `settings` (chave/valor):
  `model` (modelo principal), `voice` (voz, se a voz estiver ativa) e
  `personality` (texto livre, usado como tom do assistente).
- **Não** criar campo de chave de API: o custo é zero, tudo vem do OpenCode.
- Ao salvar, mostrar confirmação ("Salvo") e recarregar os valores.

### 4.5. `main.ts` e `preload.ts` (Electron)

- `main.ts`: usar o Python do `.venv`
  (`.venv/Scripts/python.exe` no Windows) em vez de `"python"` solto;
  remover a variável `backendPath` não usada; manter `cwd` na raiz do
  projeto e encerrar o backend ao fechar a janela (já feito).
- `preload.ts`: ou registrar o handler `ipcMain.handle("nero:ping", ...)`
  no `main.ts` e usar o `ping` de verdade (ex.: indicador de status),
  ou remover a ponte não usada. Não deixar `ping` exposto sem handler.

### 4.6. Ajustes de base (Home e Tarefas)

- Home: botão **"Atualizar"** (recarregar o resumo) e mensagem de erro
  com botão de tentar de novo, em vez de só texto.
- Tarefas: confirmar antes de excluir (janela de confirmação simples)
  e mostrar erro da API em vez de falhar em silêncio.
- `client.ts`: centralizar o tratamento de erro (já usa `detail` da API)
  e tipar as respostas novas (ver seção 5).

## 5. Contratos da API (já prontos — não inventar campos)

Base: `http://127.0.0.1:8765/api/v1`. Erros vêm como `{"detail": "..."}`.

| Rota | Método | Entrada | Saída / status |
|---|---|---|---|
| `/tasks` | GET | `?status=&priority=` | Lista de tarefas |
| `/tasks` | POST | `{title, description?, priority?, start_date?, due_date?}` | Tarefa criada, `201` |
| `/tasks/{id}` | PUT | campos parciais, incl. `status` | Tarefa atualizada |
| `/tasks/{id}` | DELETE | — | `204` |
| `/home/summary` | GET | — | `{pending, in_progress, overdue, urgent, recommended, counts}` |
| `/chat/conversations` | POST | — | `{id, title}`, `201` |
| `/chat/conversations/{id}/messages` | POST | `{content, selected_task_id?, model?}` | `{conversation_id, answer}`; `422` se vazio; `502` se OpenCode falhar |
| `/planner/tasks/{id}/generate` | POST | `{model?}` (pode ser `{}`) | Plano com `steps`, `201`; `404` tarefa inexistente; `502` OpenCode |
| `/planner/tasks/{id}` | GET | — | Lista de planos da tarefa |
| `/planner/plans/{plan_id}` | GET | — | Plano com `steps` |
| `/planner/steps/{step_id}` | PUT | `?done=true\|false` | Etapa atualizada |
| `/distractions` | GET | — | Lista `{id, type, value, active}` |
| `/distractions` | POST | `{type: "site"\|"programa", value}` | Item criado, `201`; `422` tipo/valor inválido; `503` sem admin |
| `/distractions/{id}` | PUT | `?active=true\|false` | Item atualizado |
| `/distractions/{id}` | DELETE | — | `204` |
| `/settings` | GET | — | `{chave: valor}` |
| `/settings/{key}` | PUT | `{value}` | `{key, value}` |
| `/settings/opencode/status` | GET | — | `{connected: bool, models: [...]}` |
| `/voice/speak` | POST | `{text, voice?}` | `{ok: true}`; `503` sem `pyttsx3` |
| `/voice/transcribe` | POST | arquivo `.wav` (multipart) | `{text}`; `503` sem `faster-whisper` |
| `/vision/capture` | POST | — | `{path, size}`; `503` sem `mss` |

Tipos novos no `client.ts` (mínimo necessário): `Plan`, `PlanStep`,
`Distraction`, `Settings`, `OpenCodeStatus`, `Conversation`. Seguir o
padrão já usado para `Task`/`TaskInput`/`HomeSummary`.

## 6. Passo a passo

### Etapa 1 — Base da API no frontend (`client.ts`)

1. Abrir `src/renderer/api/client.ts` e manter o `request<T>` atual.
2. Adicionar os tipos da seção 5 e as funções:
   `createConversation`, `sendMessage`, `generatePlan`, `listPlansForTask`,
   `getPlan`, `toggleStep`, `listDistractions`, `createDistraction`,
   `toggleDistraction`, `deleteDistraction`, `getSettings`, `setSetting`,
   `opencodeStatus` (e `speak` só se a voz entrar na Fase 2).
3. Conferir: `npm.cmd run build` (ou `npx.cmd tsc -p tsconfig.main.json`
   + `npx.cmd vite build`) sem erro de TypeScript.
   **Critério:** o build passa e nenhum arquivo de página foi alterado ainda.

### Etapa 2 — Página Planejador

1. Substituir o placeholder de `Planejador.tsx` por: seletor de tarefa
   (lista de `api.listTasks()`), botão de gerar, lista de planos/etapas
   e checkbox por etapa.
2. Ao gerar, chamar `api.generatePlan(id)`; ao marcar/desmarcar, chamar
   `api.toggleStep(stepId, done)` e atualizar a tela com a resposta.
3. Conferir com o backend no ar (`start.py` ou `nero.py`):
   criar uma tarefa, gerar o plano na página e marcar uma etapa.
   **Critério:** etapas aparecem numeradas e a marcação persiste ao
   recarregar a página (o backend salva em `plan_steps`).

### Etapa 3 — Página NERO (chat)

1. Substituir o placeholder de `Nero.tsx` por: histórico, campo de texto,
   botão Enviar e botão "Nova conversa".
2. Ao abrir a página, criar a conversa; ao enviar, chamar
   `api.sendMessage(id, {content})` e mostrar a resposta.
3. Conferir com o OpenCode no ar: perguntar algo simples (ex.:
   "Responda apenas: OK") e ver a resposta na tela.
   **Critério:** a conversa funciona sem terminal, e "Nova conversa"
   limpa o histórico. Se der `502`, mostrar "OpenCode não respondeu"
   em vez de travar a página.

### Etapa 4 — Página Distrações

1. Substituir o placeholder de `Distracoes.tsx` por: formulário
   (tipo + valor), lista com ativar/desativar e remover.
2. Conferir com o app aberto **como administrador**: cadastrar
   `youtube.com` (site) e ver o domínio entrar no `hosts`; cadastrar um
   programa e ver a regra no Firewall; desativar e confirmar que sai.
   **Critério:** cadastrar, ativar, desativar e remover funcionam pela
   interface, sem usar o menu do terminal.

### Etapa 5 — Página Configurações

1. Substituir o placeholder de `Configuracoes.tsx` por: status do
   OpenCode, seletor de modelo e campos de `settings` (modelo, voz,
   personalidade).
2. Conferir: abrir a página com o OpenCode no ar (status "Conectado"
   e modelos listados), escolher um modelo, salvar e recarregar a
   página — o modelo escolhido deve continuar selecionado.
   **Critério:** salvar e recarregar preserva o valor (tabela `settings`).

### Etapa 6 — `main.ts` e `preload.ts`

1. Em `main.ts`: trocar `"python"` pelo caminho do `.venv`
   (`.venv/Scripts/python.exe` no Windows; respeitar `NERO_PYTHON` se
   definido) e remover `backendPath` não usada.
2. Em `preload.ts`/`main.ts`: registrar o handler `nero:ping` (ou remover
   o `ping` da ponte). Conferir com `npm.cmd run dev` que a janela abre
   e o backend responde em `http://127.0.0.1:8765/health`.
   **Critério:** abrir o app pelo Electron (não pelo terminal) e usar
   uma aba que chame a API — sem erro de Python errado.

### Etapa 7 — Ajustes de base (Home e Tarefas)

1. Home: botão "Atualizar" + erro com "Tentar de novo".
2. Tarefas: confirmação antes de excluir e exibição do erro da API.
3. Conferir: `npm.cmd run build` e abrir as duas abas com o backend no ar.
   **Critério:** as 6 abas abrem sem placeholder e sem erro de console.

### Etapa 8 — Conferência final da Fase 2

1. Rodar `PYTHONPATH=. .\.venv\Scripts\python.exe -m pytest tests/ -q`
   (esperado: 11 passando — o backend não mudou).
2. Rodar `npm.cmd run build` e abrir o app empacotado
   (`release\win-unpacked\NERO.exe`) ou via `npm.cmd run dev`.
3. Checklist manual das 6 abas (ver seção 8).
4. Commit com mensagem clara (ex.: `Fase 2: interface simples completa`)
   e push no GitHub (`cronoss1/nero`).
   **Critério:** as 6 abas funcionam com o backend e o build passa.

## 7. Regras durante a Fase 2

1. **Uma etapa por vez.** Não comece a próxima antes de conferir a atual.
2. **Arquivos pequenos.** Até 100 linhas quando possível; se a página
   passar disso, divida em componente (ex.: formulário e lista separados).
3. **Interface nunca toca o banco.** Tudo passa pelo backend via `client.ts`.
4. **Custo zero.** Só OpenCode + voz local. Se uma ideia pedir chave ou
   conta nova, troque a solução.
5. **Sem subagentes.** Tudo no agente principal (a chave é dividida).
6. **PT-BR** em textos de interface, comentários e mensagens de erro.
7. **Git a cada etapa conferida.** Commit pequeno, mensagem clara.
8. **Não inventar campo de API.** Se faltar algo, confira a rota real
   em `backend/api/` antes de mudar o `client.ts`.

## 8. Critérios de pronto (checklist da Fase 2)

- [ ] `client.ts` com chat, planejador, distrações e configurações tipados
- [ ] Planejador: gerar plano, ver etapas, marcar/desmarcar
- [ ] NERO: conversar, nova conversa, erro `502` tratado
- [ ] Distrações: cadastrar, ativar/desativar, remover (como administrador)
- [ ] Configurações: status do OpenCode, escolher modelo, salvar e recarregar
- [ ] `main.ts` usa o Python do `.venv`; `backendPath` removida
- [ ] `preload.ts` com handler `nero:ping` ou ponte simplificada
- [ ] Home e Tarefas com atualizar/tentar de novo e confirmação ao excluir
- [ ] `npm run build` passa; `pytest` passa (11 testes)
- [ ] As 6 abas conferidas com o backend no ar
- [ ] Commit e push no GitHub

## 9. Fora de escopo (fica para a Fase 3)

Avatar flutuante, notificações (tarefa vencendo, bloqueio), backup
automático do `nero.db`, tema claro/escuro, visual refeito, assinatura
do instalador e voz por microfone na interface (a transcrição por
`faster-whisper` ainda não está instalada no `.venv`).

## 10. Problemas comuns

| Sintoma | Causa / solução |
|---|---|
| Página em branco / "Backend não conectado" | Backend parado: rode `.\.venv\Scripts\python.exe start.py` ou abra pelo Electron (Etapa 6) |
| `502 Erro no OpenCode` no chat/planejador | OpenCode parado: `opencode serve --port 4096 --service` |
| Distração dá `503` | Sem permissão de administrador: feche e abra o app como administrador |
| `npm run build` falha em `main.ts` | Conferir se o caminho do `.venv` está certo para o seu Windows |
| Chat responde vazio | Aguarde: o backend faz polling até `finish == "stop"` (pode levar ~20 s) |
| `python-multipart` ausente | `.\.venv\Scripts\python.exe -m pip install python-multipart` |

---

**Próximo passo:** seguir a Etapa 1 da seção 6 e marcar o progresso em
`PROGRESSO-FASE-2.md`. Ao terminar, a Fase 3 (visual final) começa de
onde a Fase 2 parou.
