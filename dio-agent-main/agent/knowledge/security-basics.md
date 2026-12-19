# Fundamentos de Seguranca da Informacao

## Principios de Seguranca (Triade CIA)

### Confidencialidade
Garantir que a informacao seja acessada apenas por pessoas autorizadas.
Exemplos: senhas com hash, criptografia, controle de acesso.

### Integridade
Garantir que a informacao nao seja alterada indevidamente.
Exemplos: hash de verificacao, assinatura digital, logs de auditoria.

### Disponibilidade
Garantir que sistemas continuem funcionando.
Exemplos: backups, redundancia, protecao contra DDoS.

## Boas praticas

- manter sistemas atualizados;
- utilizar autenticacao forte;
- aplicar menor privilegio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.

## Vulnerabilidades comuns (OWASP Top 10 - resumo)

- SQL Injection (CWE-89): entrada do usuario concatenada em query SQL.
  Correcao: queries parametrizadas (? placeholders + tupla de parametros).
- XSS (CWE-79): script injetado em pagina web.
  Correcao: escapar saida e validar entrada.
- Autenticacao quebrada: senhas fracas ou em texto puro.
  Correcao: hash forte (bcrypt/argon2) e MFA.
- Exposicao de dados sensiveis: dados sem criptografia.
  Correcao: criptografia em transito (HTTPS) e em repouso.

## Como o agente deve responder

Ao analisar um codigo, o GuardiAI deve:
1. Identificar a vulnerabilidade e seu CWE;
2. Classificar a severidade (critico, alto, medio, baixo);
3. Explicar como um atacante exploraria a falha, com exemplo de payload;
4. Citar a tecnica correspondente no MITRE ATT&CK;
5. Reescrever o codigo corrigindo a falha de forma segura;
6. Sugerir praticas adicionais (hash de senhas, ORM, logs).