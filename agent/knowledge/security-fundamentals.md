# Fundamentos de Segurança da Informação e AppSec

## Conceitos essenciais

- **Ativo:** sistema, aplicação, dado ou serviço que precisa ser protegido.
- **Ameaça:** evento ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza em software, configuração ou processo que pode ser explorada.
- **Risco:** combinação contextual de probabilidade e impacto.
- **Mitigação:** medida que reduz probabilidade, impacto ou exposição.

## Princípios de segurança

- **Confidencialidade:** somente pessoas autorizadas acessam a informação.
- **Integridade:** os dados não são alterados indevidamente.
- **Disponibilidade:** sistemas e informações permanecem acessíveis quando necessários.
- **Menor privilégio:** cada componente e usuário recebe apenas as permissões necessárias.

## SQL Injection

SQL Injection ocorre quando dados controlados pelo usuário são incorporados à sintaxe de uma consulta SQL. O problema comum é concatenar entradas em uma string SQL, permitindo que parte da entrada altere a lógica da consulta.

**Classificação:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.

**Defesa principal:** consultas parametrizadas/prepared statements. A estrutura SQL fica separada dos valores, e o driver trata a entrada como dado. Escape manual não substitui parametrização.

Outras boas práticas:

- armazenar senhas com algoritmo próprio para hashing de senha, salt exclusivo e parâmetros adequados;
- aplicar menor privilégio à conta do banco;
- limitar tentativas e registrar eventos sem gravar senhas;
- manter bibliotecas e serviços atualizados;
- validar e testar a correção com casos legítimos e entradas inválidas em laboratório.

## CWE e MITRE ATT&CK não são a mesma coisa

- **CWE** identifica tipos de fraqueza de software. Para SQL Injection, a referência relevante é CWE-89.
- **MITRE ATT&CK** descreve táticas e técnicas observadas em comportamentos adversários. T1190 — Exploit Public-Facing Application — pode ser uma referência contextual quando uma aplicação exposta à internet é explorada. Não significa que toda SQL Injection seja, por si só, T1190 nem que houve ataque neste laboratório.

## Avaliação de risco

A severidade deve considerar pelo menos:

1. **Impacto:** dados, contas, operações ou serviços que poderiam ser afetados.
2. **Probabilidade:** exposição, facilidade de exploração, pré-requisitos e controles existentes.
3. **Contexto:** ambiente local, homologação ou produção; internet ou rede interna; privilégios do componente.

Não inventar CVSS nem classificar como crítico sem evidência suficiente. Indicar quando a classificação é preliminar.
