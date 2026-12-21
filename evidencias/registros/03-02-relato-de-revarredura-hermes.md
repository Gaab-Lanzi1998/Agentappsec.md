Varredura feita em duas frentes: estática (todas as chamadas de execução de SQL e qualquer montagem de query com f-string, format ou concatenação) e dinâmica (testes reais com os payloads
contra o app.py atual). Não há mais nenhum execute no código além dos dois do arquivo, e ambos usam consulta fixa com parâmetros.

Veredito: a SQL Injection foi mitigada no agent/app.py. Não encontrei caminho de injeção que funcione.

O que mudou e por que bloqueia

A query agora é:

    SELECT password_hash, password_salt FROM usuarios WHERE username = ?

com o valor passado separado em (usuario,). O driver trata o input como dado, não como parte do comando SQL. O senha nunca entra no SQL: o usuário é localizado só pelo username e a senha é
conferida depois, com PBKDF2 (600 mil iterações), salt por usuário e hmac.compare_digest. A resposta é igual para usuário inexistente e senha errada.

Varredura estática

- Só existem dois execute no projeto: o INSERT em criar_usuario (linha 31) com 3 placeholders e o SELECT no login (linha 42) com 1 placeholder.
- Nenhum f-string, .format() ou concatenação alimentando SQL. O padrão vulnerável desapareceu.

Teste dinâmico (SQLite de teste, usuário admin com senha hasheada)

14 casos, 0 falhas:

- login correto → Acesso Permitido!
- senha errada → Acesso Negado.
- ' OR '1'='1' -- no username → Acesso Negado.
- ' OR '1'='1' -- na senha → Acesso Negado.
- admin' -- e admin'-- → Acesso Negado.
- UNION com 2 colunas e UNION via senha → Acesso Negado.
- admin'; DROP TABLE usuarios; -- → Acesso Negado, e a tabela continuou com 1 usuário (nada foi executado).
- usuário vazio, None, senha None, 5000 caracteres, comentário /* → Acesso Negado.

O login legítimo continua funcionando, então a correção não quebrou o fluxo normal.

Dois pontos que você precisa saber antes de publicar (não são SQL Injection, mas são falhas reais)

1. Compatibilidade com o banco antigo. Se banco_de_dados.db ainda tiver as colunas antigas (username, password), o login agora levanta OperationalError: no such column: password_hash. É falha,
   não bypass — ninguém entra — mas o login fica fora do ar. É preciso migrar o banco para password_hash/password_salt antes de trocar o código em produção.

2. Migração das senhas atuais. Testei uma linha legada com senha em texto puro no schema novo: ela é negada, mesmo com a senha correta. Ou seja, sem migração nenhuma entra ninguém. O caminho
   usual é rehash no primeiro login (comparando com o campo legado e trocando pelo hash) ou forçar reset de senha para todos.

Falhas adicionais que a varredura não cobriu e que eu recomendaria tratar

- Enumeração por tempo: usuário inexistente sai antes de calcular o hash, então a resposta pode ser um pouco mais rápida que usuário existente com senha errada. Diferença pequena, mas
  mensurável. Dá para corrigir calculando um hash fictício quando o usuário não existe.
- Sem limite de tentativas nem log: com 600 mil iterações cada tentativa já custa CPU, mas ainda vale rate limit por IP/usuário e registro de falhas (sem gravar senha).
- Se isso for web: sessão, cookies HttpOnly/Secure/SameSite, HTTPS e não logar senha ficam fora do arquivo, porque ele só tem a função de login.

Observação: o app_secure.py que eu tinha criado não está mais na pasta — o app.py já traz o código corrigido. Também removi o pycache que minha varredura gerou na pasta.

Quer que eu aplique o hash fictício para fechar o detalhe de enumeração por tempo?