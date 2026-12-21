# Skills do DIO Agent

Uma **skill** é um roteiro passo a passo que ensina o agente a executar uma tarefa específica. O estudante não precisa chamar a skill manualmente: o agente identifica a necessidade e segue o `SKILL.md` correspondente.

| Skill | Para que serve |
|---|---|
| `study-plan` | Organiza o que estudar, em que ordem e em quanto tempo. |
| `unblock-challenge` | Conduz o estudante até a solução de um desafio sem entregar tudo pronto. |
| `explain-concept` | Explica conceitos com analogias e exemplos. |
| `web-search` | Pesquisa informações atuais e cita fontes. |
| `portfolio-review` | Revisa projetos, README, código e evidências. |
| `ai-builder-path` | Ajuda a escolher uma Formação da Carreira AI Builder. |
| `vulnerability-analysis` | Analisa vulnerabilidades de forma defensiva e contextual. |

## Como criar uma skill

1. Crie uma pasta dentro de `skills/` com nome curto em inglês.
2. Adicione um `SKILL.md` com `name` e `description` no frontmatter.
3. Registre a skill na tabela de `AGENTS.md` e neste README.
4. Para o Hermes, mantenha uma cópia da skill do projeto em `.hermes/skills/`.
5. Teste o fluxo e registre apenas resultados realmente observados.
