# NERO — Documento Base do Projeto

**Versão:** 1.0  
**Status:** Documento inicial aprovado  
**Finalidade:** Consolidar as decisões, requisitos, tecnologias e arquiteturas definidas para o projeto NERO.

---

# 1. Apresentação do projeto

## 1.1. O que é o NERO?

O NERO é um aplicativo desktop para Windows que tem como objetivo funcionar como um assistente pessoal inteligente, combinando inteligência artificial, gerenciamento de tarefas, planejamento, organização pessoal e controle de distrações.

O projeto não deve ser desenvolvido apenas como um gerenciador de tarefas com inteligência artificial integrada.

A proposta é construir um assistente inteligente que utiliza um sistema de produtividade como base para organizar as atividades do usuário, compreender seu contexto e ajudá-lo a executar suas tarefas.

## 1.2. Objetivos principais

- Organizar tarefas e compromissos.
- Criar planejamentos automaticamente utilizando inteligência artificial.
- Acompanhar o progresso das atividades.
- Oferecer assistência contextual por meio de IA.
- Permitir comunicação por texto e voz.
- Permitir análise da tela mediante autorização.
- Controlar distrações durante a execução de tarefas.
- Permitir utilização de modelos de IA locais e online.
- Manter os dados armazenados localmente.
- Oferecer uma interface moderna, organizada e personalizável.

## 1.3. Público e utilização inicial

A primeira versão será desenvolvida para uso individual, sem suporte inicial a múltiplos usuários.

O aplicativo será executado localmente no Windows.

---

# 2. Diretrizes fundamentais do desenvolvimento

O projeto será desenvolvido com auxílio de ferramentas e agentes de inteligência artificial, mas deverá permanecer compreensível e fácil de manter pelo proprietário do projeto.

O usuário possui maior conhecimento em Python e está iniciando sua experiência em programação de aplicações.

Por isso, a arquitetura deverá priorizar:

1. Facilidade de compreensão.
2. Código organizado e modular.
3. Facilidade de manutenção.
4. Documentação detalhada.
5. Baixa complexidade desnecessária.
6. Possibilidade de substituir tecnologias e integrações.
7. Desenvolvimento gradual, com versões funcionais.

As inteligências artificiais utilizadas no desenvolvimento deverão respeitar essas diretrizes.

Não deverão criar soluções excessivamente complexas quando existir uma alternativa mais simples que atenda aos requisitos.

---

# 3. Tecnologias escolhidas

## 3.1. Python — Lógica principal

Python será a linguagem prioritária do projeto e responsável pela maior parte da lógica de negócio.

Sua utilização incluirá:

- Funcionamento do cérebro do NERO.
- Integração com provedores de IA.
- Gerenciamento de tarefas.
- Planejamento inteligente.
- Gerenciamento de memória e contexto.
- Integração com serviços de voz.
- Captura e processamento de informações da tela.
- Funcionamento do bloqueador de distrações.
- Comunicação com o banco de dados.

O objetivo é concentrar a lógica principal em Python, aproveitando o conhecimento já existente do desenvolvedor nessa linguagem.

## 3.2. Electron — Aplicativo desktop

Electron será utilizado para transformar o projeto em um aplicativo desktop para Windows.

Responsabilidades:

- Gerenciamento da janela principal.
- Inicialização e encerramento do aplicativo.
- Integração com a bandeja do Windows.
- Gerenciamento da janela do avatar.
- Comunicação com o backend Python.
- Recursos específicos da interface desktop.

## 3.3. React — Interface

React será utilizado para construir a interface visual.

Responsabilidades:

- Navegação entre as abas.
- Componentes visuais.
- Painéis e cartões.
- Gerenciador de tarefas.
- Chat com o NERO.
- Configurações.
- Interface do planejador.

## 3.4. TypeScript — Organização da interface

TypeScript será utilizado junto com React.

Objetivos:

- Melhorar a organização do código.
- Definir os tipos de informações.
- Facilitar a manutenção.
- Reduzir erros de comunicação entre componentes.

## 3.5. SQLite — Banco de dados

SQLite será utilizado para armazenar os dados localmente.

Inicialmente, o banco armazenará:

- Tarefas.
- Prioridades e prazos.
- Planejamentos.
- Etapas dos planejamentos.
- Histórico de conversas.
- Configurações.
- Preferências do usuário.

## 3.6. Resumo tecnológico

| Tecnologia | Responsabilidade |
|---|---|
| Python | Lógica principal e serviços |
| Electron | Aplicativo desktop |
| React | Interface |
| TypeScript | Organização e tipagem |
| SQLite | Armazenamento local |

---

# 4. Arquitetura geral

O NERO será organizado em camadas, mantendo separadas a interface, a lógica de negócio, as integrações e o armazenamento.

## 4.1. Diagrama geral

```text
                 NERO
          APLICATIVO DESKTOP
       Electron + React + TypeScript
                    |
                    |
              Comunicação
                    |
                    v
             BACKEND PYTHON
                    |
       +------------+------------+
       |            |            |
       v            v            v
   Inteligência  Produtividade  Windows
       |            |            |
       |            |            |
       v            v            v
    Cérebro       Tarefas      Bloqueador
    Memória       Planejador   Bandeja
    OpenCode      Prioridades  Recuperação
    Voz           Prazos
       |
       v
   AI PROVIDER
       |
   +---+------------------+
   |                      |
   v                      v
OpenCode              Outros provedores
   |
   +----------------------+
   |
   v
Modelos locais e online

                    |
                    v
               SQLite
           Banco de dados
                    |
                    v
                  docs/
          Documentação do projeto
```

## 4.2. Comunicação entre as partes

O Electron será responsável pela aplicação desktop e interface.

O backend Python será responsável pela lógica e execução das funcionalidades.

A comunicação entre Electron e Python deverá acontecer por uma interface bem definida.

A implementação detalhada dessa comunicação será especificada na documentação técnica futura.

## 4.3. Separação de responsabilidades

A interface não deverá acessar diretamente o banco de dados.

As operações deverão passar pelos serviços responsáveis.

Exemplo:

```text
Usuário
   |
   v
Interface de tarefas
   |
   v
Serviço de tarefas (Python)
   |
   v
Repositório de dados
   |
   v
SQLite
```

Essa organização permitirá modificar uma funcionalidade sem precisar reconstruir partes não relacionadas do aplicativo.

---

# 5. Estrutura de navegação do NERO

O aplicativo será organizado em seis abas principais.

## 5.1. Home

Será o painel inicial do aplicativo.

Deverá apresentar:

- Tarefas pendentes.
- Tarefas em andamento.
- Tarefas prioritárias.
- Tarefas atrasadas.
- Tarefas com prazos próximos.
- Destaque para a tarefa recomendada para execução.

A Home deverá utilizar informações de prioridade, prazo e status para ajudar o usuário a decidir o que fazer.

## 5.2. Tarefas

Será responsável pelo gerenciamento das atividades.

Deverá permitir:

- Criar tarefas.
- Editar tarefas.
- Excluir tarefas.
- Consultar tarefas.
- Alterar status.
- Definir prioridades.
- Definir prazos.
- Consultar planejamentos.
- Consultar histórico.

A interface poderá utilizar uma organização visual inspirada em quadros Kanban.

## 5.3. Planejador

Será responsável pela organização das tarefas em etapas.

O usuário poderá selecionar uma tarefa e solicitar que o NERO crie um planejamento utilizando inteligência artificial.

O planejamento deverá:

- Dividir a tarefa em etapas.
- Apresentar instruções.
- Permitir acompanhar o progresso.
- Permitir marcar etapas como concluídas.
- Permitir consultar as etapas pendentes.

A IA poderá sugerir alterações no planejamento, mas alterações deverão ser autorizadas pelo usuário.

## 5.4. Distrações

Será responsável pelo controle de sites e programas que prejudicam a produtividade.

Funcionalidades previstas:

- Cadastro de sites.
- Cadastro de programas.
- Ativação do bloqueador.
- Desativação do bloqueador.
- Acompanhamento do estado do bloqueio.
- Integração com o Windows.
- Recuperação de bloqueios antigos.

O funcionamento detalhado será definido na documentação específica do bloqueador.

## 5.5. NERO

Será a área de comunicação com o assistente inteligente.

Deverá oferecer:

- Chat por texto.
- Comunicação por áudio.
- Histórico de conversas.
- Contexto das tarefas.
- Acesso às ferramentas especializadas.
- Análise de tela mediante autorização.
- Possibilidade de utilizar um avatar flutuante.

O NERO deverá compreender o contexto do aplicativo e utilizar as informações disponíveis para oferecer respostas relevantes.

## 5.6. Configurações

Será responsável pela personalização do aplicativo.

Deverá permitir configurar:

- Provedor de inteligência artificial.
- Modelo principal.
- Modelos auxiliares.
- Personalidade do NERO.
- Voz.
- Avatar.
- Tema claro ou escuro.
- Notificações.
- Inicialização com o Windows.
- Preferências do aplicativo.

---

# 6. Sistema de tarefas, prioridades e prazos

O gerenciamento de tarefas será uma das funcionalidades centrais do NERO.

## 6.1. Informações das tarefas

Cada tarefa deverá possuir:

| Campo | Descrição |
|---|---|
| ID | Identificador único |
| Título | Nome da tarefa |
| Descrição | Detalhes da atividade |
| Prioridade | Nível de importância |
| Data de criação | Registro automático |
| Início previsto | Data planejada para começar |
| Prazo | Data limite de conclusão |
| Status | Situação atual |
| Planejamento | Etapas associadas |
| Histórico | Registro das alterações |

## 6.2. Níveis de prioridade

Serão utilizados quatro níveis:

| Prioridade | Significado |
|---|---|
| Urgente | Necessita de atenção imediata |
| Alta | Deve ser executada prioritariamente |
| Média | Importante, mas sem urgência elevada |
| Baixa | Pode ser realizada posteriormente |

## 6.3. Status das tarefas

Os status previstos são:

- Pendente.
- Em progresso.
- Concluída com contorno.
- Concluída.

## 6.4. Participação da inteligência artificial

O NERO poderá:

- Recomendar prioridades.
- Identificar tarefas atrasadas.
- Identificar prazos próximos.
- Recomendar qual tarefa executar primeiro.
- Sugerir mudanças nos prazos.
- Ajudar a organizar tarefas.

Entretanto, alterações nas tarefas realizadas pela IA deverão exigir autorização do usuário.

---

# 7. Cérebro principal do NERO

O NERO utilizará uma arquitetura de assistente central com ferramentas especializadas.

Não será desenvolvido inicialmente como um conjunto de inteligências artificiais independentes.

A proposta é possuir um cérebro principal que interpreta as solicitações e utiliza ferramentas específicas para executar operações.

## 7.1. Arquitetura conceitual

```text
                 NERO
            CÉREBRO PRINCIPAL
                    |
          Interpretação de contexto
                    |
          Identificação da intenção
                    |
          Seleção de ferramentas
                    |
       +------------+------------+
       |            |            |
       v            v            v
    Tarefas      Planejador     Visão
       |            |            |
       +------------+------------+
                    |
                    v
                Permissões
                    |
                    v
              Banco de dados
```

## 7.2. Ferramentas especializadas

### Tarefas

Responsável por consultar, criar e atualizar tarefas.

### Planejador

Responsável por criar etapas, organizar atividades e acompanhar o progresso.

### Visão

Responsável por analisar capturas de tela autorizadas pelo usuário.

### Permissões

Responsável por controlar operações que necessitam de autorização.

## 7.3. Contexto compartilhado

O cérebro deverá conseguir consultar informações relevantes do aplicativo.

Exemplo:

O usuário possui uma tarefa chamada:

"Configurar acesso remoto às câmeras da empresa."

O NERO deverá conseguir identificar:

- Qual tarefa está selecionada.
- Qual é sua descrição.
- Quais etapas foram criadas.
- Quais etapas foram concluídas.
- Qual é a próxima etapa.
- Quais dúvidas estão relacionadas à atividade.

O objetivo é permitir assistência contextual, evitando que o usuário precise explicar tudo novamente em cada conversa.

## 7.4. Controle de operações

A IA não deverá possuir acesso irrestrito às funcionalidades internas.

As operações deverão acontecer por meio de ferramentas controladas pelo aplicativo.

Alterações importantes deverão exigir autorização.

---

# 8. Integração com OpenCode e provedores de IA

O OpenCode será a primeira integração utilizada pelo NERO para gerenciamento de modelos.

Entretanto, ele não deverá ser uma dependência obrigatória do aplicativo.

## 8.1. Objetivo

Permitir que o usuário aproveite os modelos já disponíveis em seu ambiente OpenCode.

Isso inclui:

- Modelos pagos online.
- Modelos gratuitos.
- Modelos locais.
- Diferentes provedores de inteligência artificial.

A disponibilidade dependerá das configurações, autenticações e compatibilidade de cada provedor com a integração.

## 8.2. Arquitetura substituível

O NERO utilizará uma camada de integração chamada conceitualmente de AI Provider.

```text
                  NERO
                    |
             CÉREBRO PRINCIPAL
                    |
                 AI PROVIDER
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
     OpenCode   Provedor     Futuras
                direto       integrações
        |
        v
  Modelos locais e online
```

## 8.3. Integração inicial com OpenCode

A integração deverá permitir:

- Consultar os modelos disponíveis.
- Identificar modelos e provedores.
- Selecionar o modelo principal.
- Selecionar modelos auxiliares.
- Enviar mensagens.
- Receber respostas.
- Gerenciar sessões de conversa.
- Testar a conexão.

A comunicação deverá utilizar preferencialmente a API local do OpenCode.

O NERO não deverá depender de comandos manuais no terminal para cada mensagem enviada.

## 8.4. Substituição de provedores

Caso o usuário decida deixar de utilizar o OpenCode, deverá ser possível implementar outro conector sem reconstruir o cérebro do NERO.

A camada AI Provider deverá manter uma interface padronizada para os diferentes conectores.

## 8.5. Modelos por função

O aplicativo poderá permitir a seleção de modelos diferentes para determinadas atividades.

Exemplos:

| Função | Modelo |
|---|---|
| Cérebro principal | Modelo escolhido pelo usuário |
| Planejamento | Modelo especializado |
| Tarefas simples | Modelo econômico ou local |
| Análise de imagens | Modelo com suporte a visão |
| Transcrição de áudio | Serviço de reconhecimento de voz |
| Resposta falada | Serviço de síntese de voz |

A disponibilidade dependerá dos recursos oferecidos por cada modelo e provedor.

---

# 9. Personalidade e voz

A personalidade do NERO deverá ser independente do modelo de inteligência artificial utilizado.

A voz também deverá ser independente do modelo.

Serão três componentes separados:

| Componente | Responsabilidade |
|---|---|
| Modelo de IA | Raciocínio e geração de respostas |
| Personalidade | Comportamento e estilo de comunicação |
| Voz | Características da comunicação falada |

Essa separação permitirá:

- Trocar o modelo sem perder a personalidade.
- Trocar a voz sem modificar o modelo.
- Alterar a personalidade sem reconstruir o sistema de áudio.
- Utilizar diferentes provedores.

---

# 10. Bloqueador de distrações

O bloqueador deverá funcionar em nível do Windows, permitindo controlar o acesso a sites e programas cadastrados.

## 10.1. Regra principal

**O bloqueador somente poderá funcionar enquanto o NERO estiver em execução.**

Ele não deverá continuar bloqueando o computador indefinidamente depois que o aplicativo for encerrado.

## 10.2. Funcionamento esperado

| Situação | Comportamento |
|---|---|
| NERO aberto | Bloqueador pode funcionar |
| NERO minimizado | Bloqueador continua funcionando |
| NERO fechado normalmente | Bloqueios são removidos |
| NERO encerrado pelo Gerenciador de Tarefas | Bloqueios devem ser removidos |
| NERO iniciado novamente | Verifica e recupera possíveis bloqueios antigos |

## 10.3. Bandeja do Windows

O aplicativo deverá possuir um ícone na bandeja do Windows, próximo ao relógio.

Esse ícone deverá permitir:

- Abrir o NERO.
- Consultar o estado do bloqueador.
- Ativar o bloqueador.
- Desativar o bloqueador.
- Encerrar o aplicativo.

A desativação deverá ser acessível sem a necessidade de abrir a janela principal.

## 10.4. Encerramento forçado

O projeto deverá possuir um mecanismo auxiliar de monitoramento.

A proposta é:

1. O NERO ativa os bloqueios temporários.
2. Um processo auxiliar acompanha a execução do aplicativo.
3. Caso o processo principal seja encerrado, o auxiliar identifica a situação.
4. O auxiliar remove os bloqueios.
5. Na próxima inicialização, o aplicativo verifica se existem regras antigas.
6. Se encontrar regras abandonadas, realiza a recuperação.

Também deverá existir um mecanismo de recuperação para situações em que o processo auxiliar falhe.

As regras de bloqueio deverão possuir mecanismos de expiração e recuperação.

Não será considerada garantida a limpeza instantânea se todos os processos responsáveis pela recuperação forem encerrados ou se ocorrer uma falha grave do Windows.

## 10.5. Princípios de segurança

- O usuário deverá conseguir desativar o bloqueador.
- O aplicativo não deverá impedir seu próprio encerramento.
- A recuperação deverá ser documentada.
- As permissões utilizadas deverão ser limitadas ao necessário.
- O bloqueio deverá ser temporário e controlado.

---

# 11. Armazenamento e funcionamento offline

## 11.1. Armazenamento

Inicialmente, todos os dados do usuário serão armazenados localmente.

O SQLite será utilizado como banco de dados principal.

Não haverá dependência de um servidor externo para armazenar as tarefas e configurações.

## 11.2. Funcionamento offline

O NERO deverá funcionar sem internet quando utilizar recursos e modelos locais compatíveis.

Funcionalidades que dependam de provedores online continuarão exigindo conexão.

A interface, as tarefas, os planejamentos já armazenados e as configurações deverão permanecer acessíveis localmente.

---

# 12. Histórico e privacidade

O aplicativo deverá armazenar histórico das conversas e informações relevantes.

O usuário deverá ter controle sobre esse histórico.

Os dados deverão permanecer armazenados localmente inicialmente.

A captura de tela deverá acontecer mediante autorização do usuário.

O acesso da inteligência artificial às funcionalidades internas deverá respeitar o sistema de permissões.

---

# 13. Avatar e funcionamento em segundo plano

O avatar flutuante será opcional.

O usuário poderá escolher se deseja utilizá-lo.

O projeto deverá permitir funcionamento em segundo plano e integração com a bandeja do Windows.

As opções de inicialização com o Windows e os modos de funcionamento serão detalhadas posteriormente.

---

# 14. Estrutura de pastas do projeto

A organização deverá facilitar a localização dos arquivos e a manutenção por desenvolvedores iniciantes.

Estrutura inicial proposta:

```text
NERO/
│
├── src/
│   │
│   ├── main/
│   │   ├── main.ts
│   │   ├── windows/
│   │   └── services/
│   │
│   ├── renderer/
│   │   ├── components/
│   │   ├── pages/
│   │   │   ├── Home/
│   │   │   ├── Tarefas/
│   │   │   ├── Planejador/
│   │   │   ├── Distracoes/
│   │   │   ├── Nero/
│   │   │   └── Configuracoes/
│   │   └── styles/
│   │
│   ├── backend/
│   │   ├── main.py
│   │   ├── api/
│   │   ├── core/
│   │   ├── services/
│   │   │   ├── ai/
│   │   │   ├── voice/
│   │   │   ├── tasks/
│   │   │   ├── planner/
│   │   │   └── blocker/
│   │   └── models/
│   │
│   ├── database/
│   │   ├── migrations/
│   │   └── repositories/
│   │
│   └── shared/
│       ├── types/
│       └── constants/
│
├── docs/
│
├── tests/
│
├── README.md
└── ...
```

Essa estrutura é uma proposta inicial de organização. Os arquivos e módulos serão definidos detalhadamente durante o planejamento técnico.

A pasta `backend/` representa a parte Python, enquanto `main/` e `renderer/` representam as partes do Electron.

---

# 15. Documentação obrigatória do projeto

A pasta `docs/` deverá conter toda a documentação do NERO.

Ela será a referência oficial para desenvolvedores e agentes de inteligência artificial.

Estrutura proposta:

```text
docs/
│
├── 00-PROJETO/
│   ├── VISAO-GERAL.md
│   ├── OBJETIVOS.md
│   ├── REQUISITOS.md
│   └── ROADMAP.md
│
├── 01-ARQUITETURA/
│   ├── ARQUITETURA-GERAL.md
│   ├── TECNOLOGIAS.md
│   ├── COMUNICACAO.md
│   └── ESTRUTURA-DO-CODIGO.md
│
├── 02-INTERFACE/
│   ├── HOME.md
│   ├── TAREFAS.md
│   ├── PLANEJADOR.md
│   ├── DISTRACOES.md
│   ├── NERO.md
│   └── CONFIGURACOES.md
│
├── 03-INTELIGENCIA-ARTIFICIAL/
│   ├── CEREBRO.md
│   ├── OPENCODE.md
│   ├── PROVEDORES.md
│   ├── PERSONALIDADE.md
│   ├── MEMORIA.md
│   └── FERRAMENTAS.md
│
├── 04-SERVICOS/
│   ├── TAREFAS.md
│   ├── PLANEJADOR.md
│   ├── VOZ.md
│   ├── CAPTURA-DE-TELA.md
│   └── BLOQUEADOR.md
│
├── 05-BANCO-DE-DADOS/
│   ├── ESTRUTURA.md
│   ├── TABELAS.md
│   └── MIGRACOES.md
│
├── 06-SEGURANCA/
│   ├── PERMISSOES.md
│   ├── PRIVACIDADE.md
│   └── RECUPERACAO.md
│
├── 07-DESENVOLVIMENTO/
│   ├── INSTALACAO.md
│   ├── COMO-EXECUTAR.md
│   ├── PADROES-DE-CODIGO.md
│   ├── TESTES.md
│   └── COMPILACAO.md
│
├── 08-MANUTENCAO/
│   ├── SOLUCAO-DE-PROBLEMAS.md
│   ├── HISTORICO-DE-ALTERACOES.md
│   └── DECISOES-TECNICAS.md
│
└── INDICE.md
```

## 15.1. Regra de documentação

Toda funcionalidade criada ou modificada deverá possuir documentação correspondente.

As inteligências artificiais responsáveis pelo desenvolvimento deverão:

1. Explicar o que foi criado.
2. Informar os arquivos modificados.
3. Explicar como a funcionalidade funciona.
4. Identificar as tecnologias utilizadas.
5. Atualizar a documentação correspondente.
6. Atualizar os testes.
7. Registrar limitações e problemas conhecidos.

A documentação deverá explicar não somente o que cada parte faz, mas também como foi implementada e onde seu código está localizado.

O objetivo é permitir que o proprietário do projeto consiga compreender e realizar manutenções sem depender exclusivamente de inteligência artificial.

---

# 16. Padrões obrigatórios para agentes de IA

Todas as inteligências artificiais que participarem do desenvolvimento deverão seguir estas regras:

- Não criar arquivos gigantes.
- Não concentrar funcionalidades diferentes no mesmo arquivo.
- Não duplicar funcionalidades existentes.
- Não modificar módulos não relacionados sem necessidade.
- Utilizar nomes claros e consistentes.
- Manter uma arquitetura modular.
- Documentar funções e componentes importantes.
- Atualizar a documentação após alterações.
- Criar ou atualizar testes.
- Informar problemas conhecidos.
- Explicar as alterações realizadas.
- Priorizar soluções simples e fáceis de manter.

As IAs deverão respeitar a arquitetura estabelecida e não poderão substituir tecnologias ou modificar decisões importantes sem registrar e justificar a proposta.

---

# 17. Roadmap inicial

O desenvolvimento será dividido em versões funcionais.

| Versão | Objetivo |
|---|---|
| 0.1 | Estrutura do aplicativo e interface |
| 0.2 | Banco de dados e gerenciamento de tarefas |
| 0.3 | Prioridades, prazos e Home |
| 0.4 | Planejador com IA |
| 0.5 | Cérebro principal do NERO |
| 0.6 | Personalidade e voz |
| 0.7 | Captura de tela e avatar |
| 0.8 | Bloqueador de distrações |
| 1.0 | Aplicativo completo e estável |

Cada versão deverá ser testada e apresentar funcionamento adequado antes de avançar para a próxima.

---

# 18. Decisões consolidadas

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
| Arquitetura de IA | Substituível |
| Personalidade | Independente do modelo |
| Voz | Independente do modelo |
| Alterações pela IA | Mediante autorização |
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

---

# 19. Decisões ainda pendentes

Este documento não pretende antecipar todas as decisões técnicas.

Os seguintes pontos deverão ser detalhados na documentação completa:

- Framework e protocolo definitivo da comunicação entre Electron e Python.
- Implementação do bloqueador de sites e programas.
- Mecanismo de monitoramento e recuperação dos bloqueios.
- Tecnologias específicas para voz.
- Tecnologia para captura e análise da tela.
- Estratégia de memória do NERO.
- Estrutura definitiva do banco de dados.
- Interface definitiva de integração com provedores de IA.
- Gerenciamento de sessões e contexto.
- Configuração do avatar.
- Sistema de notificações.
- Empacotamento e distribuição do aplicativo.
- Estratégia de testes e segurança.

Nenhuma dessas decisões deverá ser considerada aprovada antes de ser discutida e documentada.

---

# 20. Considerações finais

O NERO será desenvolvido com foco em produtividade, inteligência artificial, facilidade de utilização e manutenção.

A arquitetura deverá permitir crescimento gradual, sem criar dependências desnecessárias entre funcionalidades.

Python será a linguagem principal da lógica, aproveitando o conhecimento do desenvolvedor.

Electron, React e TypeScript serão utilizados para oferecer uma interface desktop moderna.

O OpenCode será a primeira integração para gerenciamento de modelos de inteligência artificial, mas o sistema deverá permitir substituí-lo futuramente.

A documentação será considerada parte integrante do projeto. Toda funcionalidade deverá possuir explicação sobre seu funcionamento, implementação e localização no código.

**Este documento representa a base aprovada do projeto NERO e servirá como referência para a elaboração da documentação técnica completa.**

Qualquer mudança importante deverá ser registrada na documentação e nas decisões técnicas do projeto.