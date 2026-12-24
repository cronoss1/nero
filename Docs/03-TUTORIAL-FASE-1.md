# Tutorial — Testar a Fase 1 do NERO

A Fase 1 é o sistema completo em **1 terminal**: um comando sobe o
OpenCode e o backend. Este tutorial testa tudo com `curl` e `pytest`,
sem abrir a interface do Electron.

## 1. Pré-requisitos

- Windows 11, Python 3.15, Node 26, Git 2.56 (já conferidos no projeto).
- OpenCode instalado (`opencode --version` deve responder).
- Pasta do projeto: `C:\Users\Cronoss\Documents\Projeto Nero`.

## 2. Usar o sistema no terminal (menu interativo)

O jeito mais fácil de usar a Fase 1 é o menu interativo:

```powershell
cd "C:\Users\Cronoss\Documents\Projeto Nero"
.\.venv\Scripts\python.exe nero.py
```

Ele sobe o OpenCode e o backend se preciso e mostra o menu:

```
=== NERO (terminal) ===
1. Ver tarefas   2. Criar tarefa   3. Concluir tarefa
4. Planejar tarefa   5. Conversar com o NERO
6. Distrações   0. Sair
```

- **1** lista as tarefas; **2** cria uma (título, prioridade, prazo);
  **3** conclui uma pelo ID; **4** gera etapas com IA para uma tarefa;
  **5** abre o chat (digite vazio para voltar); **6** lista e cadastra
  sites/programas bloqueados; **0** sai.

> Se preferir só subir os serviços (sem menu), use `start.py` — a
> seção 3 abaixo testa as rotas com `curl`.

## 3. Subir tudo em 1 terminal (só os serviços)

```powershell
cd "C:\Users\Cronoss\Documents\Projeto Nero"
.\.venv\Scripts\python.exe start.py
```

O que acontece:

1. Se o OpenCode não estiver na porta 4096, o `start.py` sobe
   `opencode serve --port 4096 --service`.
2. O backend FastAPI sobe em `http://127.0.0.1:8765`.
3. `Ctrl+C` encerra os dois.

> Se o backend já estiver rodando, o `start.py` avisa
> "Backend já está rodando" e sai sem erro — use outro terminal para
> os testes. Se aparecer `Errno 10048` (porta 8765 ocupada), feche o
> terminal antigo com `Ctrl+C` e rode de novo.

## 4. Teste rápido (30 segundos)

```powershell
curl http://127.0.0.1:8765/health
# Esperado: {"status":"ok"}
```

## 5. Testar as rotas com curl

### 4.1 Tarefas

```powershell
# Criar
curl -X POST http://127.0.0.1:8765/api/v1/tasks `
  -H "Content-Type: application/json" `
  -d '{"title":"Estudar Python","priority":"alta"}'

# Listar
curl http://127.0.0.1:8765/api/v1/tasks

# Resumo da Home
curl http://127.0.0.1:8765/api/v1/home/summary
```

Esperado: a tarefa criada aparece com `status: "pendente"` e o resumo
conta pendentes, em andamento e atrasadas.

### 4.2 Chat (precisa do OpenCode no ar)

```powershell
# Criar conversa
curl -X POST http://127.0.0.1:8765/api/v1/chat/conversations

# Enviar mensagem (troque o ID pelo retornado acima)
curl -X POST http://127.0.0.1:8765/api/v1/chat/conversations/1/messages `
  -H "Content-Type: application/json" `
  -d '{"content":"Responda apenas: OK"}'
```

Esperado: `{"conversation_id": 1, "answer": "OK"}`.
Se der `502`, o OpenCode não está respondendo — veja a seção 7.

### 4.3 Planejador

```powershell
# Gerar etapas para uma tarefa (troque o ID)
curl -X POST http://127.0.0.1:8765/api/v1/planner/tasks/1/generate `
  -H "Content-Type: application/json" -d '{}'

# Ver o plano
curl http://127.0.0.1:8765/api/v1/planner/plans/1
```

Esperado: um plano com várias etapas (`steps`), cada uma com
`position`, `title` e `instructions`.

### 4.4 Distrações

```powershell
# Cadastrar um site (escreve no arquivo hosts)
curl -X POST http://127.0.0.1:8765/api/v1/distractions `
  -H "Content-Type: application/json" `
  -d '{"type":"site","value":"youtube.com"}'

# Listar
curl http://127.0.0.1:8765/api/v1/distractions
```

> Atenção: editar o `hosts` pode pedir **administrador**. Se falhar,
> rode o terminal como administrador.

### 4.5 Voz e visão

```powershell
# Falar um texto (pyttsx3, offline)
curl -X POST http://127.0.0.1:8765/api/v1/voice/speak `
  -H "Content-Type: application/json" -d '{"text":"Olá, sou o NERO."}'

# Capturar a tela (salva um PNG temporário)
curl -X POST http://127.0.0.1:8765/api/v1/vision/capture
```

Esperado: `{"ok": true}` na voz e um caminho de arquivo PNG na visão.

### 4.6 Status do OpenCode

```powershell
curl http://127.0.0.1:8765/api/v1/settings/opencode/status
```

Esperado: `{"connected": true, "models": [...]}` com dezenas de modelos.

## 6. Rodar os testes automatizados

```powershell
cd "C:\Users\Cronoss\Documents\Projeto Nero"
$env:PYTHONPATH = "."
.\.venv\Scripts\python.exe -m pytest tests/ -q
```

Esperado: `11 passed`. Os testes criam e apagam uma tarefa de verdade
no banco `data/nero.db`.

## 7. Checklist da Fase 1

- [ ] `start.py` sobe backend + OpenCode em 1 terminal
- [ ] `GET /health` responde `{"status":"ok"}`
- [ ] Criar, listar e excluir uma tarefa
- [ ] Chat responde (ex.: `OK`)
- [ ] Planejador gera etapas para uma tarefa
- [ ] `pytest` passa (11 testes)
- [ ] Push no GitHub: `git push` (repo: `cronoss1/nero`)

## 8. Problemas comuns

| Sintoma | Causa / solução |
|---|---|
| `Address already in use` na 8765 | Backend já rodando: feche o terminal antigo |
| `502 Erro no OpenCode` | OpenCode parado: rode `opencode serve --port 4096 --service` |
| `401` em `http://127.0.0.1:4096/api/model` | Normal: servidor no ar, só falta a senha (o backend já usa a de `~/.config/opencode/service.json`) |
| `python-multipart` ausente | `.\.venv\Scripts\python.exe -m pip install python-multipart` |
| `hosts` não grava | Rode o terminal como administrador |
| Chat responde vazio | Aguarde: o backend faz polling até `finish == "stop"` (pode levar ~20 s) |

## 9. Próximo passo

Fase 2: interface simples completa (páginas Planejador, NERO, Distrações
e Configurações). Veja `PROGRESSO.md`.
