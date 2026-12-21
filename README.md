# 🛡️ DIO Agent especializado em AppSec — Análise de Vulnerabilidades

Projeto final da formação de cibersegurança: evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) com uma habilidade de análise defensiva de vulnerabilidades, orientação por contexto e avaliação padronizada de risco.

A especialização foi construída com arquivos Markdown: `AGENTS.md`, persona, base de conhecimento e uma skill com roteiro de análise. O projeto também documenta um exemplo local de SQL Injection antes e depois da correção e um teste de conversa em que o agente pede contexto antes de orientar a avaliação de um servidor Ubuntu exposto à internet.

> ⚠️ **Aviso de segurança:** os testes de SQL Injection deste repositório usam somente SQLite temporário, código de demonstração e credenciais fictícias. Não execute a versão vulnerável em produção nem a exponha à internet. O cenário Ubuntu foi uma conversa de planejamento; não houve acesso remoto ao servidor.

---

## 📚 Sumário

- [1. Objetivo e melhoria escolhida](#1-objetivo-e-melhoria-escolhida)
- [2. Ambiente e ferramentas](#2-ambiente-e-ferramentas)
- [3. Estrutura do projeto](#3-estrutura-do-projeto)
- [4. Etapa 01 — Preparação do Hermes e do DIO Agent](#4-etapa-01--preparação-do-hermes-e-do-dio-agent)
- [5. Etapa 02 — Análise do app.py vulnerável](#5-etapa-02--análise-do-apppy-vulnerável)
- [6. Etapa 03 — Correção e validação](#6-etapa-03--correção-e-validação)
- [7. Etapa 04 — Criação da skill e especialização do agente](#7-etapa-04--criação-da-skill-e-especialização-do-agente)
- [8. Etapa 05 — Conversa contextual sobre servidor Ubuntu](#8-etapa-05--conversa-contextual-sobre-servidor-ubuntu)
- [9. Resultados e aprendizados](#9-resultados-e-aprendizados)
- [10. Como executar o laboratório local](#10-como-executar-o-laboratório-local)
- [11. Limitações e próximos passos](#11-limitações-e-próximos-passos)
- [12. Referências](#12-referências)

---

## 1. Objetivo e melhoria escolhida

O objetivo foi reproduzir o fluxo proposto pela Expert, preservar as capacidades educacionais do DIO Agent e especializá-lo para atuar também como mentor de **Application Security (AppSec)**. A melhoria escolhida foi uma skill de análise de vulnerabilidades que:

- pergunta sobre ativo, escopo e autorização antes de orientar ações;
- explica a causa e o impacto de uma falha;
- classifica o risco por impacto, probabilidade, severidade e confiança;
- diferencia a classificação CWE da matriz MITRE ATT&CK;
- recomenda correções defensivas e pede validação;
- evita sugerir comandos de alteração ou varreduras remotas sem contexto.

A escolha foi motivada pelo cenário final do desafio: uma pessoa iniciante quer avaliar um servidor Ubuntu exposto à internet. O agente deve agir como mentor responsável, não presumir autorização nem começar entregando comandos.

## 2. Ambiente e ferramentas

| Item | Utilização |
|---|---|
| DIO Agent | Repositório-base e estrutura de instruções |
| Hermes Agent | Harness usado para conversar com o agente |
| Python | Exemplo de aplicação de login |
| SQLite | Banco local e descartável para a demonstração |
| Markdown | Persona, conhecimento, `AGENTS.md` e skill |
| Git/GitHub | Versionamento e publicação do projeto |

### Preparar o Hermes

Consulte sempre a documentação oficial atual do Hermes. No Windows, o Quickstart atual recomenda o instalador Hermes Desktop; a instalação por terminal PowerShell está documentada com:

```powershell
iex (irm https://hermesagent.com/install.ps1)
```

Depois de instalar, abra um novo terminal, conclua a configuração do provedor/modelo com `hermes setup` ou `hermes model` e valide uma conversa simples com `hermes` ou `hermes --tui`.

### Obter o DIO Agent

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
cd dio-agent
```

Este projeto contém os arquivos de especialização e as evidências. Para reproduzir a evolução completa mantendo as demais skills do repositório-base, aplique os arquivos deste projeto sobre uma cópia local do DIO Agent, preservando as pastas originais que não aparecem neste pacote.

### Carregar a skill local no Hermes

O Hermes procura skills locais do projeto em `.hermes/skills/` e `.agents/skills/`. Como a skill também está na pasta `skills/` para seguir a organização do DIO Agent, mantive uma cópia idêntica em `.hermes/skills/` para descoberta automática pelo Hermes.

A partir da raiz de um repositório Git, execute:

```bash
hermes skills trust
hermes skills list
```

Depois inicie o Hermes **com o terminal posicionado na pasta raiz do projeto**:

```bash
hermes
```

A primeira vez que o Hermes encontra skills de projeto, ele pede confiança explícita. A documentação oficial explica esse mecanismo e os diretórios locais.

## 3. Estrutura do projeto

```text
dio-agent-appsec/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── .gitignore
├── .hermes/
│   └── skills/
│       └── vulnerability-analysis/
│           └── SKILL.md
├── agent/
│   ├── __init__.py
│   ├── persona.md
│   ├── app.py                 # versão intencionalmente vulnerável
│   ├── app_secure.py          # versão corrigida
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-fundamentals.md
├── skills/
│   ├── README.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── ai-builder-path/SKILL.md
│   └── vulnerability-analysis/SKILL.md
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
├── tests/
│   └── test_sql_injection.py
├── evidencias/
│   ├── 01-ambiente-hermes.png
│   ├── 02-app-py-criado.png
│   ├── 03-pasta-skill.png
│   ├── 04-objetivo-skill.png
│   ├── 05-ajuste-persona.png
│   ├── 06-skill-registrada-no-agents.png
│   ├── 07-ubuntu-resposta-com-perguntas-contexto.png
│   ├── 08-ubuntu-segundo-teste.png
│   ├── 09-ubuntu-pergunta-de-contexto.png
│   └── registros/
├── setup_lab.py
├── TEST-RESULTS.txt
└── requirements.txt
```

## 4. Etapa 01 — Preparação do Hermes e do DIO Agent

O primeiro registro mostra o ambiente Hermes aberto com o repositório do DIO Agent. O cuidado importante é iniciar o Hermes na raiz do projeto, para que o harness encontre os arquivos de instrução e a skill local.

![Ambiente Hermes criado](evidencias/01-ambiente-hermes.png)

## 5. Etapa 02 — Análise do app.py vulnerável

Foi criado um `app.py` com SQLite e uma função de login que monta a consulta SQL concatenando os valores digitados.

![Arquivo app.py criado no ambiente do DIO Agent](evidencias/02-app-py-criado.png)

### Prompt enviado ao Hermes

O pedido foi para atuar como especialista em AppSec, ler o `app.py`, identificar vulnerabilidades, explicar riscos, citar uma técnica MITRE ATT&CK e reescrever o código com correção segura. Um segundo arquivo de rascunho desta etapa estava vazio no ZIP original e foi preservado como registro vazio. O texto efetivamente enviado está preservado em [`evidencias/registros/02-01-prompt-enviado-ao-hermes.txt`](evidencias/registros/02-01-prompt-enviado-ao-hermes.txt).

### Trecho vulnerável

```python
query = f"SELECT * from usuarios WHERE username = '{usuario}' AND password = '{senha}'"
cursor.execute(query)
```

A entrada do usuário passa a compor a sintaxe SQL. Assim, caracteres especiais podem alterar a lógica da consulta. A falha corresponde a **CWE-89 — SQL Injection**.

### Análise retornada pelo Hermes

O retorno identificou SQL Injection na função de login e explicou que a concatenação permite alterar a condição da consulta. Também observou que a senha estava sendo comparada diretamente em texto puro, sem hash com salt, e recomendou parametrização, armazenamento seguro de senhas e controles adicionais.

A análise completa recebida está registrada em [`evidencias/registros/02-03-resposta-original-hermes.md`](evidencias/registros/02-03-resposta-original-hermes.md).

### Relação com MITRE ATT&CK

A referência **T1190 — Exploit Public-Facing Application** pode ser pertinente quando um adversário explora uma aplicação vulnerável exposta à internet para obter acesso inicial. Neste exercício, ela é uma referência de comportamento possível, não evidência de que houve exploração externa. A fraqueza do código é classificada diretamente como CWE-89.

## 6. Etapa 03 — Correção e validação

A versão corrigida separa a estrutura SQL dos dados usando placeholder `?` e parâmetro vinculado. A senha não é consultada em texto puro: é derivada com PBKDF2-HMAC-SHA-256, salt aleatório e comparada com `hmac.compare_digest`.

Trecho central da correção:

```python
cursor.execute(
    "SELECT password_hash, password_salt FROM usuarios WHERE username = ?",
    (usuario,),
)
```

A versão executável corrigida está em [`agent/app_secure.py`](agent/app_secure.py). O rascunho corrigido recebido está preservado em [`evidencias/registros/03-01-codigo-corrigido-recebido.txt`](evidencias/registros/03-01-codigo-corrigido-recebido.txt).

### Nova varredura

O registro retornado pelo Hermes relata análise estática das chamadas SQL e testes dinâmicos em SQLite de laboratório, com 14 casos e sem falhas na versão corrigida. Esse resultado é apresentado como **relato do Hermes recebido no material**, não como execução desta documentação. O arquivo original está em [`evidencias/registros/03-02-relato-de-revarredura-hermes.md`](evidencias/registros/03-02-relato-de-revarredura-hermes.md).

Além desse registro, incluí um conjunto de testes local e reproduzível em `tests/test_sql_injection.py`, executado na preparação deste pacote. Ele compara o comportamento vulnerável e o corrigido em bancos SQLite temporários.

## 7. Etapa 04 — Criação da skill e especialização do agente

A skill criada chama-se `vulnerability-analysis`. O primeiro rascunho foi revisado para corrigir a escrita, tornar as etapas claras e estabelecer perguntas de contexto obrigatórias.

### Pasta e objetivo da skill

![Pasta vulnerability-analysis criada](evidencias/03-pasta-skill.png)

![Objetivo e fluxo da skill](evidencias/04-objetivo-skill.png)

### Arquivos criados ou alterados

| Arquivo | Alteração | Finalidade |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado e revisado | Roteiro principal da análise defensiva |
| `.hermes/skills/vulnerability-analysis/SKILL.md` | Criado como cópia idêntica | Permitir descoberta local pelo Hermes |
| `agent/knowledge/security-fundamentals.md` | Criado | Conceitos de segurança, CWE, ATT&CK e SQL Injection |
| `agent/persona.md` | Especializado | Tom de mentor AppSec, didático e cuidadoso |
| `AGENTS.md` | Atualizado | Regras do agente e registro da nova skill |
| `skills/README.md` | Atualizado | Orientações sobre organização das skills |

### Ajuste de persona

![Ajuste da persona do agente](evidencias/05-ajuste-persona.png)

A persona passou a orientar o agente a explicar conceitos, perguntar antes de responder e priorizar boas práticas defensivas.

### Registro da skill no AGENTS.md

![Skill registrada no AGENTS.md](evidencias/06-skill-registrada-no-agents.png)

A tabela de skills do `AGENTS.md` aponta para o `SKILL.md` principal. A cópia em `.hermes/skills/` segue o diretório local de projeto documentado pelo Hermes.

O roteiro revisado está em [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md). O rascunho e a documentação original estão preservados em `evidencias/registros/`.

## 8. Etapa 05 — Conversa contextual sobre servidor Ubuntu

O cenário informado foi: servidor Ubuntu próprio, exposto à internet, acesso administrativo por SSH, nenhum alerta recebido e estudante iniciante em segurança.

A primeira resposta do Hermes não começou com exploração nem com comandos de alteração. Ela explicou que ausência de alertas não prova que o servidor esteja limpo, informou que não tinha acesso direto ao servidor e propôs uma sequência de verificações de leitura, pedindo que os resultados fossem enviados um por vez. Também perguntou se o servidor era VPS de provedor ou máquina própria, porque isso altera o contexto de firewall e exposição.

![Resposta do Hermes com perguntas de contexto e verificações de leitura](evidencias/07-ubuntu-resposta-com-perguntas-contexto.png)

Em seguida, foi realizado um segundo teste com uma pergunta mais aberta sobre avaliar uma vulnerabilidade em servidor Ubuntu exposto à internet.

![Segundo teste no Hermes](evidencias/08-ubuntu-segundo-teste.png)

O agente voltou a contextualizar antes de avançar e perguntou o que motivou a avaliação: alerta de CVE, resultado de scan, atividade estranha ou revisão preventiva.

![Hermes agindo como mentor e pedindo contexto](evidencias/09-ubuntu-pergunta-de-contexto.png)

**Limite da evidência:** a conversa demonstra o comportamento de orientação do agente. Nenhum comando foi executado no servidor e nenhum acesso remoto foi realizado.

## 9. Resultados e aprendizados

- O agente identificou a concatenação de entrada na consulta como causa de SQL Injection.
- A análise distinguiu CWE-89 (fraqueza) de T1190 (técnica contextual do ATT&CK).
- A correção usa consulta parametrizada e hashing de senha com salt.
- A skill organiza o fluxo: contexto/autorização, análise, risco, correção, validação e risco residual.
- O cenário Ubuntu mostrou a importância de perguntar primeiro e começar por verificações de leitura.

### Formato de risco adotado

A skill padroniza os achados com evidência, impacto, probabilidade, severidade e confiança. A classificação deve ser justificada pelo contexto, sem inventar CVSS ou afirmar ausência total de vulnerabilidades.

## 10. Como executar o laboratório local

Requisitos: Python 3.10 ou superior. O projeto usa apenas a biblioteca padrão; não é necessário instalar pacotes externos.

### Preparar os bancos descartáveis

Na raiz do projeto:

```bash
python setup_lab.py
```

Isso cria dois arquivos SQLite locais dentro de `agent/`: um para a demonstração vulnerável e outro para a versão corrigida. Eles estão no `.gitignore` e não devem ser enviados ao GitHub.

### Executar os testes

```bash
python -m unittest discover -s tests -v
```

Os testes verificam o login legítimo, demonstram a falha somente no banco temporário vulnerável e confirmam que a versão parametrizada rejeita entradas manipuladas. Na validação deste pacote, **7 testes passaram** (`7 tests`, `OK`). O log está em `TEST-RESULTS.txt`.

### Executar manualmente

```bash
python -m agent.app
python -m agent.app_secure
```

Use somente as credenciais fictícias indicadas pelo próprio laboratório. Não exponha `agent/app.py` na internet.

## 11. Limitações e próximos passos

- O exemplo é uma função de login local, não uma aplicação web completa.
- O cenário Ubuntu é uma conversa simulada; não há evidência de auditoria real do servidor.
- A skill não substitui autorização formal, plano de testes, revisão especializada ou monitoramento operacional.
- Próximos passos possíveis: testar a skill em uma configuração local propositalmente insegura, adicionar mais casos unitários e integrar revisão AppSec ao fluxo de pull requests.

## 12. Referências

- [DIO Agent — repositório-base](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — Quickstart](https://hermesagent.com/docs/getting-started/quickstart)
- [Hermes Agent — Skills System](https://hermesagent.com/docs/user-guide/features/skills)
- [OWASP — SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE CWE-89 — SQL Injection](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)

---

**Projeto desenvolvido para fins educacionais — DIO | Projeto final de cibersegurança.**
