# NERO — Como construir o projeto, passo a passo

**Versão:** 2.0 — Fase 1 concluída (24/12/2026)  
**Status:** Guia de construção — Fase 1 pronta (`nero.py` no terminal); Fase 2 e 3 a seguir  
**Base:** `01-DOCUMENTO-COMPLETO.md` (decisões e sugestões)  
**Finalidade:** Levar o projeto do zero ao aplicativo funcionando, em etapas pequenas, cada uma conferível antes de seguir para a próxima.

> Regra de ouro: faça uma etapa, confira com um comando, só depois comece a próxima. Se algo falhar, corrija só o erro e confira de novo. Nada de "deve funcionar".

> Regra de custo: **nada de pagar por mais nada.** Toda a inteligência vem do OpenCode (assinaturas que você já paga) e toda a voz roda local. Se uma etapa pedir uma conta nova ou uma chave nova, pare e troque a solução por uma local.

---

## 0. Antes de começar: ambiente

### 0.1. Verificar o que já está instalado

```powershell
python --version
node --version
npm --version
git --version
```

Esperado: Python 3.11+, Node 20+, Git instalado. Se o `npm` der erro de política de execução no PowerShell, rode uma vez:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 0.2. Criar o repositório

```powershell
git init
git add .
git commit -m "Documentação inicial do projeto NERO"
```

### 0.3. Criar a estrutura de pastas

Crie as pastas da seção 5 do documento completo. Comece só com o essencial da v0.1 e crie as demais conforme a versão chegar.

---

## 1. Etapa 1 — v0.1: estrutura e interface

### 1.1. Criar o projeto Electron + React + TypeScript

```powershell
npm create vite@latest nero-app -- --template react-ts
cd nero-app
npm install
npm install electron electron-builder --save-dev
```

### 1.2. Criar o backend Python mínimo

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn httpx
```

Crie `backend/main.py` com uma rota de saúde:

```python
from fastapi import FastAPI

app = FastAPI(title="NERO Backend")


@app.get("/health")
def health():
    return {"status": "ok"}
```

### 1.3. Ligar Electron e Python

No `main.ts` do Electron, ao abrir a janela, iniciar o processo Python (`python backend/main.py`) e encerrar ao fechar o app. A interface chama `http://127.0.0.1:8765/health` e mostra "Backend conectado" quando responder.

### 1.4. Criar as 6 abas vazias

Páginas: `Home`, `Tarefas`, `Planejador`, `Distracoes`, `Nero`, `Configuracoes`. Menu lateral fixo à esquerda; clique troca o conteúdo. Sem dados ainda.

### 1.5. Conferir a v0.1

```powershell
npm run dev
```

Janela abre, as 6 abas navegam, o indicador mostra backend conectado. Se falhar, leia o erro do terminal e corrija só ele.

---

## 2. Etapa 2 — v0.2: banco de dados e tarefas

### 2.1. Criar a primeira migration

Crie `database/migrations/001_tasks.sql` com a tabela `tasks` (ver seção 6 do documento completo). Crie um script `database/apply_migrations.py` que aplica os arquivos em ordem na inicialização.

### 2.2. Criar o repositório de tarefas

`database/repositories/tasks.py`: funções `create`, `list_all`, `update`, `delete`, `get_by_id`, usando `sqlite3` da biblioteca padrão.

### 2.3. Criar o serviço e as rotas

`backend/services/tasks/service.py` valida os dados (título obrigatório, prioridade válida). `backend/api/tasks.py` expõe:

```text
GET    /api/v1/tasks
POST   /api/v1/tasks
PUT    /api/v1/tasks/{id}
DELETE /api/v1/tasks/{id}
```

### 2.4. Ligar a interface

Página `Tarefas`: formulário de nova tarefa, lista com status, edição e exclusão. A interface chama a API, nunca o banco.

### 2.5. Conferir a v0.2

```powershell
curl http://127.0.0.1:8765/api/v1/tasks
```

Criar uma tarefa pela interface e ver ela aparecer na lista e sobreviver ao fechamento e reabertura do app.

---

## 3. Etapa 3 — v0.3: prioridades, prazos e Home

### 3.1. Adicionar campos e regras

Migration `002_priorities.sql` (se ainda não estiver na 001): prioridade (`urgente`, `alta`, `media`, `baixa`), `due_date`, `start_date`, status com os 4 valores definidos.

### 3.2. Regras de negócio

- Tarefa atrasada: `due_date` anterior a hoje e status diferente de concluída.
- Recomendação: pendente/em progresso com maior prioridade e prazo mais próximo.

### 3.3. Página Home

Mostra: pendentes, em andamento, prioritárias, atrasadas, prazos próximos e a tarefa recomendada. Sem formulário aqui: a Home só apresenta e sugere.

### 3.4. Conferir a v0.3

Criar tarefas com prioridades e prazos diferentes e ver a Home ordenar e recomendar corretamente.

---

## 4. Etapa 4 — v0.4: planejador com IA

### 4.1. Criar a camada AI Provider

`backend/services/ai/provider.py`: classe base com `list_models()`, `chat()`, `test_connection()`. Implementar primeiro o conector OpenCode (API local dele).

### 4.2. Criar o planejador

`backend/services/planner/service.py`: recebe uma tarefa, pede ao modelo uma lista de etapas com instruções, salva em `plans` e `plan_steps`.

### 4.3. Página Planejador

Selecionar tarefa, gerar planejamento, marcar etapas como concluídas, ver progresso. A IA pode sugerir ajustes, mas só aplica com autorização do usuário.

### 4.4. Conferir a v0.4

Escolher uma tarefa real, gerar o planejamento e marcar as etapas até concluir.

---

## 5. Etapa 5 — v0.5: cérebro principal

### 5.1. Criar o cérebro

`backend/services/ai/brain.py`: recebe a mensagem, monta o contexto (tarefa selecionada, etapas, fatos, últimas mensagens), escolhe a ferramenta e executa. Ferramentas: `tasks`, `planner`, `vision`, `permissions`.

### 5.2. Criar o chat

Página `Nero`: campo de texto, histórico, botão de nova conversa. O backend salva em `conversations` e `messages`.

### 5.3. Conferir a v0.5

Conversar pedindo "o que devo fazer agora?" e ver a resposta usar a tarefa selecionada sem precisar explicar tudo de novo.

---

## 6. Etapa 6 — v0.6: personalidade e voz

### 6.1. Personalidade

Configuração separada do modelo: tom, estilo e regras de comunicação, aplicadas como prompt de sistema. Trocar a personalidade não muda o modelo.

### 6.2. Voz (custo zero, tudo local)

Instalar `faster-whisper` (transcrição local, modelo `base` ou `small`) e `pyttsx3` (síntese com as vozes do Windows). Botão de microfone no chat; resposta pode ser lida em voz alta. Voz configurável (masculina/feminina, tom) em Configurações. Sem conta, sem chave, sem internet.

### 6.3. Conferir a v0.6

Falar uma tarefa por voz, ver transcrita, e ouvir a resposta do NERO.

---

## 7. Etapa 7 — v0.7: captura de tela e avatar

### 7.1. Captura de tela

`backend/services/vision/capture.py` com `mss`. Captura só após confirmação do usuário; envia a imagem ao modelo com visão **já disponível no OpenCode**; apaga a imagem temporária depois.

### 7.2. Avatar flutuante

Janela Electron transparente, sempre no topo, arrastável. Clique abre a aba NERO. Ligar/desligar em Configurações.

### 7.3. Conferir a v0.7

Pedir "olhe minha tela" e ver a análise; ativar o avatar e clicar nele.

---

## 8. Etapa 8 — v0.8: bloqueador de distrações

### 8.1. Sites

Editar o `hosts` do Windows ao ativar o bloqueio (pedir permissão de administrador). Remover ao desativar ou ao expirar.

### 8.2. Programas

Verificar processos a cada 2 segundos; se um programa bloqueado abrir, encerrá-lo e registrar no log.

### 8.3. Watchdog

`backend/watchdog.py`: verifica a cada 3 segundos se o processo principal existe. Se não existir, limpa o `hosts` e encerra. Na inicialização, o NERO verifica regras antigas e pergunta se quer removê-las.

### 8.4. Conferir a v0.8

Ativar o bloqueio, tentar abrir um site e um programa bloqueados, fechar o NERO pelo Gerenciador de Tarefas e confirmar que os bloqueios sumiram.

---

## 9. Etapa 9 — v1.0: empacotar e distribuir

### 9.1. Empacotar o backend

PyInstaller em modo `one-dir`, incluindo o executável no app Electron.

### 9.2. Gerar o instalador

```powershell
npm run build
```

`electron-builder` gera o instalador NSIS para Windows.

### 9.3. Conferir a v1.0

Instalar em uma pasta limpa, abrir o app, criar tarefas, conversar, planejar e bloquear. Se tudo funcionar, a v1.0 está pronta.

---

## 10. Regras durante todo o desenvolvimento

1. **Uma etapa por vez.** Não comece a próxima antes de conferir a atual.
2. **Arquivos pequenos.** Até 100 linhas quando possível; um tema por arquivo.
3. **Interface nunca toca o banco.** Tudo passa pelo backend.
4. **IA só sugere.** Alterações importantes pedem autorização.
5. **Custo zero.** Toda inteligência vem do OpenCode; toda voz é local. Se uma etapa pedir pagamento, troque a solução.
6. **Documentar ao terminar.** Atualizar `Docs/` e o `PROGRESSO.md` na mesma etapa.
7. **Testar antes de avançar.** `pytest` no backend, Vitest no frontend, checklist manual por versão.
8. **Não inventar.** Se uma decisão não estiver no documento completo, registre a sugestão e a justificativa antes de implementar.
9. **Git a cada etapa.** Commit com mensagem clara ao final de cada etapa conferida.

---

## 11. Checklist rápido de início

- [ ] Ambiente verificado (Python, Node, Git)
- [ ] Repositório criado e commit inicial
- [ ] Estrutura de pastas criada
- [ ] v0.1 funcionando: janela, 6 abas, backend `/health`
- [ ] v0.2 funcionando: tarefas persistidas
- [ ] v0.3 funcionando: Home com prioridades e prazos
- [ ] v0.4 funcionando: planejador com IA
- [ ] v0.5 funcionando: cérebro com contexto
- [ ] v0.6 funcionando: voz e personalidade
- [ ] v0.7 funcionando: captura de tela e avatar
- [ ] v0.8 funcionando: bloqueador
- [ ] v1.0 empacotada e testada

---

**Este guia acompanha o `01-DOCUMENTO-COMPLETO.md`. Se uma decisão mudar, atualize os dois documentos e registre a mudança no `PROGRESSO.md`.**
