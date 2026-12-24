# Guia do Usuário — NERO Fase 1 (no computador)

Este guia é para usar o NERO no seu computador, pelo terminal. Não é
preciso abrir nenhuma janela do app: tudo funciona no menu.

## 1. Primeira vez (só uma vez)

1. Instale o Python 3.15, o Node 26, o Git e o OpenCode.
2. Baixe o projeto do GitHub (`cronoss1/nero`) e abra a pasta.
3. Crie o ambiente e instale as dependências:

```powershell
cd "C:\Users\Cronoss\Documents\Projeto Nero"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn httpx psutil mss pyttsx3 pytest python-multipart
```

## 2. Abrir o NERO

```powershell
.\.venv\Scripts\python.exe nero.py
```

- Vai aparecer o aviso de administrador (UAC): clique em **Sim**.
- O NERO sobe o OpenCode e o backend sozinho e mostra o menu.
- Para fechar, digite **0** ou aperte `Ctrl+C`.

## 3. Usar as funções

### Tarefas

- **1** — ver todas as tarefas (com ID, status, prioridade e prazo).
- **2** — criar tarefa: digite título, prioridade
  (`urgente`, `alta`, `media`, `baixa`) e prazo no formato
  `AAAA-MM-DD` (vazio = sem prazo).
- **3** — concluir: digite o ID da tarefa (o número depois de `#`).

### Planejar

- **4** — escolha o ID de uma tarefa. O NERO gera etapas com IA e
  mostra a lista numerada com instruções.

### Conversar

- **5** — abra o chat. Digite sua mensagem e aperte Enter; para voltar,
  digite vazio. O NERO usa o contexto das suas tarefas.

### Distrações

- **6** — abre o submenu:
  - **1** — adicionar: digite o site (ex.: `youtube.com` ou a URL
    completa) ou o programa (ex.: `steam`), depois o tipo.
  - **2** — remover: digite o ID. O site sai do `hosts` e o programa
    sai do Firewall.
  - **3** — ativar/desativar: digite o ID para ligar ou desligar o
    bloqueio sem apagar o cadastro.
  - **0** — voltar ao menu principal.

> Sites bloqueiam pelo arquivo `hosts` do Windows e programas pelo
> Windows Firewall. Por isso o NERO pede administrador ao abrir.

## 4. Se algo der errado

| Sintoma | Solução |
|---|---|
| Aviso de UAC não aparece | Rode o terminal como administrador |
| `Backend já está rodando` | Normal: use outro terminal para os testes |
| Site ainda abre | Feche o navegador e tente de novo (o DNS foi limpo) |
| Programa ainda abre | O Firewall bloqueia a internet; o vigia encerra o processo |
| Chat responde vazio | Aguarde ~20 s: a resposta do OpenCode é assíncrona |
| `python-multipart` ausente | `.\.venv\Scripts\python.exe -m pip install python-multipart` |

## 5. Testar tudo de uma vez

```powershell
.\.venv\Scripts\python.exe testar_funcoes.py
```

Imprime `PASS`/`FAIL` por função (health, tarefas, chat, planejador,
OpenCode, voz e captura de tela).

## 6. Próximo passo

Fase 2: interface simples completa (páginas Planejador, NERO, Distrações
e Configurações). Veja `PROGRESSO.md`.
