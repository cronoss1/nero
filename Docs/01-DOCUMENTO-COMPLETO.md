# NERO — Documento Completo do Projeto

**Versão:** 3.0 — Fase 1 concluída (24/12/2026)  
**Status:** Fase 1 implementada e testada no terminal (`nero.py`); próximas: Fase 2 (interface simples) e Fase 3 (interface final)  
**Base:** `writing-block.md` (Documento Base v1.0, aprovado)  
**Finalidade:** Consolidar tudo o que já foi decidido e sugerir uma solução concreta para cada item que ainda estava faltando, para o projeto poder começar sem travar em decisões.

> Como usar este documento: a parte 1 a 7 resume o que já estava decidido. A parte 8 é o coração do documento: cada item pendente ganha uma sugestão, o motivo da escolha e as alternativas descartadas. A parte 9 detalha o roadmap. Se houver discordância com alguma sugestão, altere a tabela da parte 8 e registre a decisão na parte 11.

---

## 1. Visão geral

### 1.1. O que é o NERO

Aplicativo desktop para Windows que funciona como assistente pessoal inteligente. Ele organiza tarefas, cria planejamentos com IA, acompanha o progresso, conversa por texto e voz, pode analisar a tela com autorização e bloqueia distrações (sites e programas) durante o foco.

### 1.2. O que o NERO não é

- Não é só um gerenciador de tarefas com IA: a IA é o centro, as tarefas são a base de contexto.
- Não é multiusuário na primeira versão: um usuário, dados locais.
- Não é um serviço em nuvem: os dados ficam no computador do usuário.

### 1.3. Público e uso inicial

Uso individual, no Windows, executado localmente. O desenvolvedor tem mais experiência em Python e está começando em programação de aplicações: a arquitetura prioriza simplicidade, arquivos pequenos e manutenção fácil.

### 1.4. Objetivos

1. Organizar tarefas e compromissos.
2. Criar planejamentos automaticamente com IA.
3. Acompanhar o progresso das atividades.
4. Oferecer assistência contextual por IA.
5. Permitir comunicação por texto e voz.
6. Permitir análise da tela mediante autorização.
7. Controlar distrações durante as tarefas.
8. Usar modelos de IA locais e online.
9. Manter os dados armazenados localmente.
10. Interface moderna, organizada e personalizável.

---

## 2. Regra de ouro: custo zero

### 2.1. A regra

**O NERO não pode exigir nenhum pagamento além das assinaturas de IA que o usuário já paga.** Nenhuma API nova, nenhum serviço novo, nenhuma licença nova. Se uma sugestão exigir pagar, ela está errada.

### 2.2. O que isso significa na prática

| Decisão | Consequência |
|---|---|
| Toda a inteligência vem do OpenCode | O NERO usa a API local do OpenCode e os modelos já configurados nele (pagos, gratuitos ou locais) |
| Nenhuma chave de API nova | Nada de OpenAI, Anthropic, Google ou outro provedor direto: tudo passa pelo OpenCode |
| Voz 100% local | Transcrição e síntese rodam no próprio computador, sem internet e sem conta |
| Banco local | SQLite, sem servidor, sem nuvem |
| Interface local | Electron + React, sem hospedagem |
| Sem atualizações automáticas pagas | Atualização manual, baixando o instalador quando quiser |

### 2.3. O que o usuário já paga (e o NERO aproveita)

- As assinaturas de IA que o usuário já tem (ex.: planos de modelos online).
- Modelos gratuitos disponíveis no OpenCode.
- Modelos locais (ex.: Ollama) rodando no computador, se o usuário instalar.

### 2.4. Se o OpenCode não estiver disponível

O NERO avisa que a IA está offline e continua funcionando: tarefas, planejamentos salvos e configurações ficam acessíveis. O cérebro só volta quando o OpenCode voltar. Não há fallback pago.

---

## 3. Decisões consolidadas

| Item | Decisão |
|---|---|
| Plataforma | Windows Desktop |
| Linguagem principal | Python |
| Interface | React + TypeScript |
| Aplicativo desktop | Electron |
| Banco de dados | SQLite |
| Armazenamento | Local |
| Usuários | Um inicialmente |
| Funcionamento offline | Sim, com recursos locais |
| Cérebro da IA | Assistente central com ferramentas |
| Gerenciador de IA inicial | OpenCode |
| Arquitetura de IA | Substituível (camada AI Provider) |
| Personalidade | Independente do modelo |
| Voz | Independente do modelo |
| Alterações pela IA | Mediante autorização do usuário |
| Histórico | Local e controlado pelo usuário |
| Bloqueador | Sites e programas no Windows |
| Duração do bloqueio | Somente enquanto o NERO estiver em execução |
| Desativação | Interface e bandeja do Windows |
| Encerramento forçado | Mecanismo auxiliar de recuperação |
| Avatar | Opcional |
| Prioridades | Urgente, alta, média e baixa |
| Prazos | Sim |
| Integrações externas | Futuras versões |
| Documentação | Pasta `docs/` obrigatória |
| **Custo** | **Zero além das assinaturas já pagas** |

---

## 4. Arquitetura

### 4.1. Camadas

```text
Interface (Electron + React + TypeScript)
        |
        v
Backend Python (lógica, serviços, integrações)
        |
        v
SQLite (dados locais)
```

A interface nunca acessa o banco diretamente. Toda operação passa por um serviço Python. Isso permite trocar a interface, o banco ou um provedor de IA sem reconstruir o resto.

### 4.2. Comunicação Electron ↔ Python (sugestão)

**Sugestão: HTTP local com FastAPI + Uvicorn.**

- O backend Python sobe como servidor local em `http://127.0.0.1:8765`.
- O Electron inicia o processo Python ao abrir e encerra ao fechar.
- A interface chama a API com `fetch` (funções em `src/renderer/api/`).
- Endpoints REST simples: `GET /health`, `GET/POST /tasks`, `POST /chat`, etc.

Por que essa escolha: é fácil de testar com `curl`, fácil de entender, funciona sem plugin extra no Electron e permite abrir a interface no navegador durante o desenvolvimento. Alternativas consideradas: `child_process` com JSON por linha (mais simples, mas sem concorrência e sem streaming fácil) e WebSocket (bom para chat em tempo real, mas mais complexo para começar). Se o chat precisar de streaming, adicionar WebSocket depois, mantendo o HTTP para o resto.

### 4.3. Cérebro principal

Um assistente central interpreta a solicitação, identifica a intenção e escolhe uma ferramenta. Ferramentas: **Tarefas**, **Planejador**, **Visão** (captura de tela) e **Permissões**. A IA não acessa o banco nem o sistema diretamente: tudo passa pelas ferramentas, e alterações importantes pedem autorização.

### 4.4. AI Provider (camada substituível)

Interface única com métodos: `list_models()`, `chat(messages)`, `stream(messages)`, `test_connection()`. O primeiro conector é o OpenCode (via sua API local). Se o usuário trocar de gerenciador, basta criar outro conector com a mesma interface.

### 4.5. Modelos por função

| Função | Sugestão |
|---|---|
| Cérebro principal | Modelo escolhido pelo usuário no OpenCode |
| Planejamento | Modelo com boa capacidade de raciocínio, já disponível no OpenCode |
| Tarefas simples | Modelo gratuito ou local, já disponível no OpenCode |
| Análise de imagens | Modelo com suporte a visão, já disponível no OpenCode |
| Transcrição de áudio | Serviço local (ver 8.4) |
| Resposta falada | Serviço local (ver 8.4) |

---

## 5. Estrutura de pastas (sugestão final)

```text
NERO/
├── PROGRESSO.md
├── README.md
├── package.json
├── electron-builder.yml
├── src/
│   ├── main/                 # Electron: janela, bandeja, avatar, ciclo de vida
│   │   ├── main.ts
│   │   ├── windows.ts
│   │   └── tray.ts
│   ├── renderer/             # React + TypeScript
│   │   ├── api/              # Chamadas à API do backend
│   │   ├── components/
│   │   ├── pages/             # Home, Tarefas, Planejador, Distracoes, Nero, Configuracoes
│   │   └── styles/
│   └── shared/                # Tipos e constantes compartilhados
├── backend/
│   ├── main.py                # Entrada do servidor FastAPI
│   ├── api/                   # Rotas HTTP
│   ├── core/                 # Config, logging, erros
│   ├── services/
│   │   ├── ai/               # Cérebro, provedores, memória
│   │   ├── voice/            # Voz e transcrição
│   │   ├── tasks/            # Tarefas, prioridades, prazos
│   │   ├── planner/          # Planejador
│   │   ├── blocker/         # Bloqueador de distrações
│   │   └── vision/           # Captura de tela
│   └── models/               # Tipos de domínio
├── database/
│   ├── migrations/           # Arquivos SQL numerados (001_..., 002_...)
│   └── repositories/         # Acesso ao SQLite
├── tests/
├── Docs/                     # Documentação do projeto
└── .env.example
```

Regras: arquivos pequenos (idealmente até 100 linhas), um tema por arquivo, nomes claros em português ou inglês consistentes (sugestão: código em inglês, textos de interface em português do Brasil).

---

## 6. Banco de dados (sugestão de estrutura)

SQLite com `sqlite3` da biblioteca padrão do Python e migrations em SQL numerados. Sem ORM no início: menos dependência, mais fácil de entender. Se o projeto crescer, avaliar SQLAlchemy depois.

### 6.1. Tabelas

| Tabela | Campos principais | Observação |
|---|---|---|
| `tasks` | id, title, description, priority, status, due_date, start_date, created_at, updated_at | Status: `pendente`, `em_progresso`, `concluida_com_contorno`, `concluida` |
| `plans` | id, task_id, created_at, source | Planejamento gerado para uma tarefa |
| `plan_steps` | id, plan_id, position, title, instructions, done | Etapas do planejamento |
| `conversations` | id, title, created_at | Sessões de conversa |
| `messages` | id, conversation_id, role, content, created_at | Histórico do chat |
| `settings` | key, value | Configurações (provedor, modelo, voz, tema) |
| `distractions` | id, type, value, active | Sites e programas bloqueados |
| `block_sessions` | id, started_at, ended_at, reason | Registro de cada bloqueio |
| `audit_log` | id, entity, action, details, created_at | Histórico de alterações |

### 6.2. Regras

- Prioridade: `urgente`, `alta`, `media`, `baixa`.
- Toda alteração de tarefa registra entrada em `audit_log`.
- Datas em formato ISO 8601 (UTC).
- Backup: cópia do arquivo `.db` em `backup/` a cada inicialização, mantendo as 5 mais recentes.

---

## 7. Interface (sugestões)

- **Navegação:** menu lateral fixo à esquerda (igual à referência do PDF original), conteúdo à direita.
- **Estado:** React Context + hooks no início. Sem Redux/Zustand até haver necessidade real.
- **Estilo:** Tailwind CSS para velocidade e consistência; tema claro/escuro com variável de tema.
- **Componentes reutilizáveis:** `TaskCard`, `PriorityBadge`, `ConfirmDialog`, `EmptyState`.
- **Acessibilidade:** botões com `aria-label`, foco visível, contraste mínimo AA.
- **Atalhos:** `Ctrl+K` para nova tarefa, `Ctrl+1..6` para trocar de aba (documentar na tela de Configurações).

---

## 8. Serviços do backend (sugestões)

| Serviço | Responsabilidade |
|---|---|
| `tasks` | CRUD de tarefas, prioridades, prazos, detecção de atrasos |
| `planner` | Gera etapas com IA, acompanha progresso, sugere ajustes |
| `ai` (cérebro) | Interpreta intenção, escolhe ferramenta, monta contexto |
| `providers` | Conectores de IA (OpenCode primeiro) |
| `memory` | Memória de curto e longo prazo (ver 8.6) |
| `voice` | Transcrição e síntese de voz (ver 8.4) |
| `vision` | Captura de tela sob autorização (ver 8.5) |
| `blocker` | Bloqueio de sites e programas (ver 8.2) |
| `settings` | Configurações e preferências |

---

## 9. Sugestões para cada item que estava faltando

### 9.1. Protocolo Electron ↔ Python

**Sugestão:** FastAPI + Uvicorn em `127.0.0.1:8765`, iniciado pelo Electron. Ver seção 4.2. Endpoints versionados em `/api/v1/...`. Erros padronizados: `{ "error": "mensagem", "code": "CODIGO" }`.

### 9.2. Bloqueador de sites e programas

**Sugestão (simples e eficaz no Windows):**

- **Sites:** editar o arquivo `hosts` do Windows (`C:\Windows\System32\drivers\etc\hosts`) redirecionando os domínios para `127.0.0.1`. Exige permissão de administrador: o NERO pede elevação ao ativar o bloqueio.
- **Programas:** verificação periódica (a cada 2 segundos) da lista de processos; se um programa bloqueado abrir, o NERO o encerra e registra no log.
- **Expiração:** cada bloqueio tem horário de expiração; ao expirar, o NERO remove as regras sozinho.

Alternativas descartadas: firewall do Windows (mais poderoso, mas mais complexo e exige regras por programa) e proxy local (mais trabalho, mais pontos de falha).

### 9.3. Monitoramento e recuperação (encerramento forçado)

**Sugestão:** processo auxiliar (`watchdog.py`) iniciado junto com o NERO. Ele verifica a cada 3 segundos se o processo principal ainda existe. Se não existir, remove as regras do `hosts` e encerra. Na inicialização, o NERO verifica se há regras antigas no `hosts` e se sim, pergunta ao usuário se quer removê-las. O watchdog também grava um arquivo de "heartbeat" para detectar falha.

### 9.4. Voz (falar e ouvir) — custo zero

**Sugestão: tudo local, sem conta e sem internet.**

- **Transcrição (fala → texto):** `faster-whisper` local, modelo pequeno (`base` ou `small`). Roda no computador, sem custo e sem internet. Alternativa: Web Speech API do navegador (grátis, mas exige internet).
- **Síntese (texto → fala):** `pyttsx3` usando as vozes já instaladas no Windows (offline, sem custo). Alternativa: `edge-tts` (vozes naturais, mas exige internet e é grátis).
- **Voz independente do modelo:** a voz é uma configuração separada (masculina/feminina, tom), aplicada na camada de síntese, sem tocar no provedor de IA.

### 9.5. Captura de tela

**Sugestão:** biblioteca `mss` para capturar a tela sob pedido do usuário, salvar como imagem temporária e enviar ao modelo com visão **já disponível no OpenCode**. A captura só acontece após confirmação (botão ou comando de voz), nunca em segundo plano contínuo. A imagem é apagada após o uso, salvo se o usuário marcar "manter no histórico".

### 9.6. Memória do NERO

**Sugestão (duas camadas):**

- **Curto prazo:** últimas mensagens da conversa atual (janela de contexto), lidas do banco.
- **Longo prazo:** tabela `facts` (novo, simples) com fatos aprendidos ("usuário prefere tarefas curtas", "projeto X tem prazo Y"), gravados só com autorização. O cérebro monta o contexto assim: tarefa selecionada + etapas + fatos relevantes + últimas mensagens.

### 9.7. Estrutura definitiva do banco

Ver seção 6. Migrations numeradas em `database/migrations/`, aplicadas em ordem na inicialização. Nunca editar o banco à mão.

### 9.8. Interface de provedores de IA

**Sugestão:** classe base `AIProvider` com `list_models()`, `chat()`, `test_connection()`. Conector OpenCode primeiro (API local dele). Segundo conector sugerido: compatível com OpenAI (`/v1/chat/completions`), que cobre muitos provedores. Configuração salva em `settings`: provedor principal, modelo principal e modelos auxiliares por função.

### 9.9. Sessões e contexto

**Sugestão:** cada conversa é uma linha em `conversations`; mensagens em `messages`. O contexto enviado ao modelo inclui: tarefa selecionada, suas etapas, fatos de memória e últimas 20 mensagens. Botão "nova conversa" cria uma sessão limpa.

### 9.10. Avatar flutuante

**Sugestão:** janela Electron transparente, sempre no topo, arrastável, com imagem PNG/SVG do avatar. Clique abre a aba NERO. Opção de ativar/desligar em Configurações. Começar com um avatar simples (ícone) e trocar a imagem depois sem mudar código.

### 9.11. Notificações

**Sugestão:** API de notificações do Electron (`new Notification(...)`), que no Windows vira toast nativo. Disparar quando: tarefa vence em 1 hora, tarefa atrasada, bloqueio ativado/desativado. Configurável em Configurações (ligar/desligar por tipo).

### 9.12. Empacotamento e distribuição

**Sugestão:** `electron-builder` gerando instalador NSIS para Windows. O backend Python é empacotado com PyInstaller (modo `one-dir`) e incluído no app. Atualizações automáticas ficam para depois da v1.0.

### 9.13. Testes e segurança

**Sugestão:** `pytest` no backend (serviços e repositórios), Vitest no frontend (componentes), teste manual com checklist por versão. Segurança: chaves e tokens em `.env` (nunca no código nem no Git), permissões limitadas ao necessário, confirmação antes de ações destrutivas.

### 9.14. Itens extras que também faltavam

| Item | Sugestão |
|---|---|
| Logging | Arquivo `logs/nero.log` com data e nível; nunca logar senhas |
| Backup | Cópia automática do `.db` a cada inicialização (ver 6.2) |
| Atalhos de teclado | Ver seção 7 |
| Temas | Claro/escuro com variável de tema; padrão escuro |
| Versionamento | Git desde o primeiro dia; uma branch por versão |
| Erros amigáveis | Mensagens claras na interface, detalhe técnico no log |
| Acessibilidade | Ver seção 7 |

---

## 10. Roadmap detalhado

| Versão | Entrega | Critério de pronto |
|---|---|---|
| 0.1 | Estrutura do app e interface | Janela abre, 6 abas navegáveis, backend responde `/health` |
| 0.2 | Banco e tarefas | Criar, editar, excluir e listar tarefas persistidas |
| 0.3 | Prioridades, prazos e Home | Home mostra pendentes, atrasadas e recomendação |
| 0.4 | Planejador com IA | Tarefa vira etapas marcáveis |
| 0.5 | Cérebro principal | Chat responde usando contexto das tarefas |
| 0.6 | Personalidade e voz | Voz configurável, chat por voz funciona |
| 0.7 | Captura de tela e avatar | Tela analisada sob pedido; avatar flutuante opcional |
| 0.8 | Bloqueador de distrações | Sites e programas bloqueados só com o app aberto |
| 1.0 | Aplicativo completo | Instalador Windows, estável, documentado |

---

## 11. Riscos e decisões futuras

- **OpenCode indisponível:** manter conector OpenAI-compatible como reserva desde a v0.5.
- **Bloqueador sem admin:** se o usuário negar elevação, mostrar aviso claro e bloquear só programas.
- **Modelo local lento:** permitir trocar para modelo online em Configurações.
- **Escopo:** não adicionar login, sincronização em nuvem nem múltiplos usuários antes da v1.0.

---

## 12. Glossário

| Termo | Significado |
|---|---|
| Cérebro | Assistente central que interpreta e escolhe ferramentas |
| AI Provider | Camada que abstrai provedores de IA |
| Watchdog | Processo auxiliar que vigia o NERO e limpa bloqueios |
| Migration | Arquivo SQL numerado que altera o banco em ordem |
| Contorno | Status de tarefa concluída com desvio do plano original |

---

**Este documento complementa o Documento Base v1.0 e serve como referência para a construção do projeto. Alterações importantes devem ser registradas aqui e no `PROGRESSO.md`.**
