# Tutorial — Usar o NERO na Fase 2 (interface)

A Fase 2 é a interface simples completa: as **6 abas** do app funcionam
com o backend, sem precisar do menu do terminal (`nero.py`). Este tutorial
mostra como abrir o sistema e usar cada aba, do zero.

## 1. Antes de começar (só uma vez)

Você já precisa ter feito a Fase 1. Se ainda não fez, confira
`Docs/04-USUARIO-FASE-1.md`. O que é preciso:

- Windows 11, Python 3.15, Node 26, Git e OpenCode instalados.
- Pasta do projeto baixada: `C:\Users\Cronoss\Documents\Projeto Nero`.
- Ambiente `.venv` criado e dependências instaladas (veja a Fase 1).

## 2. Abrir o sistema

### 2.1. Jeito mais simples (recomendado)

Abra o PowerShell na pasta do projeto e rode:

```powershell
cd "C:\Users\Cronoss\Documents\Projeto Nero"
npm.cmd run dev
```

A janela do **NERO** abre sozinha. O Electron sobe o backend Python
(`.venv`) e a interface ao mesmo tempo. Aguarde alguns segundos.

> Se o chat ou o planejador disserem que o OpenCode não respondeu,
> abra outro terminal e rode `opencode serve --port 4096 --service`
> antes de usar essas abas. O backend já sobe sozinho com o `npm run dev`.

### 2.2. Para testar distrações (sites e programas)

O bloqueio de sites usa o arquivo `hosts` e o de programas usa o
Firewall do Windows. Por isso, abra o PowerShell **como
administrador** (botão direito → "Executar como administrador") e só
depois rode o `npm.cmd run dev`. Sem administrador, a aba Distrações
mostra erro `503`.

### 2.3. Fechar o sistema

Feche a janela do NERO ou aperte `Ctrl+C` no terminal. O backend
encerra junto. Se a janela sumir mas o ícone ficar na bandeja (canto
inferior direito), clique nele e escolha **Encerrar**.

## 3. As 6 abas

O menu lateral à esquerda troca de aba. Comece pela ordem abaixo:
primeiro crie uma tarefa, depois planeje, converse e bloqueie.

### 3.1. Home — resumo do dia

- Mostra quantas tarefas há (total, pendentes, em andamento e atrasadas).
- **Recomendado para agora**: a tarefa sugerida pelo sistema.
- **Pendentes** e **Atrasadas**: cartões das tarefas.
- Botão **Atualizar**: recarrega o resumo sem fechar o app.
- Se aparecer "Backend não conectado", clique em **Tentar de novo**.

### 3.2. Tarefas — criar e acompanhar

1. No formulário do topo, digite o título da tarefa.
2. Escolha a prioridade: `urgente`, `alta`, `media` ou `baixa`.
3. (Opcional) escolha um prazo no campo de data.
4. Clique em **Adicionar**. A tarefa aparece na lista abaixo.

Para mudar o status de uma tarefa, use o menu suspenso da linha dela:

- `pendente` → `em_progresso` → `concluida` (ou `concluida_com_contorno`).

Para excluir, clique em **Excluir** e confirme na janela que aparece.
As tarefas ficam salvas no banco local e sobrevivem ao fechar o app.

### 3.3. Planejador — dividir uma tarefa em etapas

1. Na aba **Planejador**, escolha uma tarefa no menu suspenso.
2. Clique em **Gerar planejamento**. O NERO pede ao OpenCode e cria
   etapas numeradas com instruções.
3. Marque as caixinhas conforme for fazendo cada etapa. O contador
   mostra "X de Y etapas concluídas".
4. Se a tarefa já tiver um plano, ele aparece ao escolher a tarefa —
   sem precisar gerar de novo.

> Se aparecer erro de OpenCode, confira se ele está rodando
> (`opencode serve --port 4096 --service`). Gerar um plano pode levar
> alguns segundos: aguarde o botão voltar de "Gerando...".

### 3.4. NERO — conversar com o assistente

1. Na aba **NERO**, digite sua mensagem e clique em **Enviar**
   (ou aperte Enter).
2. A resposta aparece abaixo, com o botão **Falar** (lê a resposta em
   voz alta, se a voz estiver configurada).
3. **Nova conversa**: limpa o histórico e começa do zero.
4. O chat pode levar alguns segundos para responder. Se aparecer
   "OpenCode não respondeu", confira o OpenCode e tente de novo.

### 3.5. Distrações — bloquear sites e programas

1. Escolha o tipo: **Site** ou **Programa**.
2. Digite o valor: site como `youtube.com` (ou a URL completa) e
   programa como `steam`.
3. Clique em **Adicionar**. O bloqueio é aplicado na hora.
4. Na lista, use **Ativar/Desativar** para ligar ou desligar sem
   apagar o cadastro, e **Remover** para excluir (com confirmação).

> Sites bloqueados ficam no arquivo `hosts` e programas no Firewall.
> Por isso o app precisa ser aberto como administrador (veja a seção 2.2).

### 3.6. Configurações — OpenCode e modelo

- **OpenCode**: mostra "Conectado" ou "Desconectado" e quantos modelos
  estão disponíveis.
- **Modelo principal**: escolha um modelo da lista (ou deixe o padrão).
- **Voz**: nome da voz do Windows (ex.: `David`, `Hazel`) — usada no
  botão **Falar** do chat.
- **Personalidade**: texto livre com o tom do assistente.
- Clique em **Salvar**. Se aparecer "Salvo", a configuração ficou
  guardada e volta ao abrir a página de novo.

> Não há campo de chave de API: o custo é zero, tudo vem do OpenCode.

## 4. Checklist rápido de teste

- [ ] Janela do NERO abre com `npm.cmd run dev`
- [ ] Home mostra o resumo e o botão Atualizar funciona
- [ ] Criar uma tarefa na aba Tarefas e mudar o status dela
- [ ] Gerar um planejamento e marcar uma etapa
- [ ] Conversar na aba NERO e receber resposta
- [ ] Cadastrar um site na aba Distrações (como administrador)
- [ ] Salvar um modelo nas Configurações e ver "Salvo"

## 5. Problemas comuns

| Sintoma | Solução |
|---|---|
| Janela não abre | Rode `npm.cmd run dev` de novo e veja o erro no terminal |
| "Backend não conectado" | Feche e abra o app; o backend sobe junto com o Electron |
| Chat/planejador sem resposta | OpenCode parado: `opencode serve --port 4096 --service` |
| Distrações com erro `503` | Abra o PowerShell como administrador e rode o app de novo |
| Resposta demora | Normal: o backend espera o OpenCode terminar (pode levar ~20 s) |
| `npm` dá erro de política de execução | Rode uma vez: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |

## 6. Próximo passo

Fase 3: visual final, avatar flutuante, notificações e backup
automático. Veja `Docs/05-FASE-2.md` e `PROGRESSO-FASE-2.md`.
