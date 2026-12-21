# Decisões de projeto da skill

## Melhoria escolhida

A skill `vulnerability-analysis` usa um fluxo defensivo com perguntas de contexto antes de orientar qualquer ação. O cenário de referência é um servidor Ubuntu exposto à internet, mas as mesmas regras servem para revisão de código e configuração.

## Por que não é uma lista de respostas prontas

O `SKILL.md` descreve um roteiro de decisão: confirmar autorização, entender o ativo, examinar evidências, avaliar risco, propor correções e validar. O agente precisa adaptar as perguntas e recomendações ao material real do estudante.

## Saída padronizada

Cada achado deve conter evidência, impacto, probabilidade, severidade, confiança, referência CWE/ATT&CK quando aplicável, correção e validação.

## Integração com os arquivos do agente

- `AGENTS.md`: direciona o agente para a skill e define limites globais.
- `agent/persona.md`: estabelece tom de mentor e especialização AppSec.
- `agent/knowledge/security-fundamentals.md`: fornece conceitos de referência.
- `.hermes/skills/vulnerability-analysis/SKILL.md`: localização de skill local de projeto reconhecida pelo Hermes.
- `skills/vulnerability-analysis/SKILL.md`: localização canônica da skill no padrão de organização do DIO Agent.
