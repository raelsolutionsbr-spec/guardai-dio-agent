# 🛡️ GuardiAI — DIO Agent especializado em Cibersegurança

> Um agente que analisa vulnerabilidades do jeito que um profissional de
> segurança faria: **entendendo o contexto**, avaliando **impacto**,
> **probabilidade** e **severidade** — e só então orientando a correção.

![Status](https://img.shields.io/badge/status-funcional-brightgreen)
![Skill](https://img.shields.io/badge/skill-vulnerability--analysis-blue)
![Foco](https://img.shields.io/badge/foco-AppSec%20%7C%20MITRE%20ATT%26CK-red)
![Base](https://img.shields.io/badge/base-dio--agent-black)

---

## 🎯 A especialização e por quê

Escolhi **segurança da informação** porque estou me formando na área —
bootcamp **AWS Cibersegurança da DIO** e curso **Santander** — e quero um
agente que me ajude a analisar código com olhar profissional, não apenas
responder direto.

A ideia central: **nunca responder sem contexto**. Antes de sugerir qualquer
comando ou correção, o GuardiAI pergunta o que o sistema faz, quem usa e onde
roda. Depois avalia o risco e orienta a correção — como um mentor de
cibersegurança faria.

---

## 🧩 O que foi criado ou alterado

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro da skill, com `name` e `description`, regras defensivas e formato fixo de análise |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Fundamentos: tríade CIA, vulnerabilidade, ameaça, risco e boas práticas |
| `agent/persona.md` | Trecho de especialização em segurança da informação |
| `AGENTS.md` | Linha da nova skill na tabela, para o agente saber quando usá-la |
| `app.py` | Código de laboratório usado nos testes (antes e depois) |

*(Os arquivos do projeto estão organizados na pasta [`dio-agent-main/`](dio-agent-main/).)*

---

## 🔍 Como o agente analisa

Toda análise segue o **mesmo formato**, para poder comparar casos:

- **Vulnerabilidade** — nome e CWE
- **Severidade** — crítico, alto, médio ou baixo
- **Impacto** — o que um atacante ganha
- **Probabilidade** — quão fácil é explorar
- **Causa raiz** — onde está o erro no código
- **MITRE ATT&CK** — técnica correspondente
- **Correção** — código reescrito de forma segura
- **Veredito** — resultado da nova varredura

### Regras defensivas

- ✅ Perguntar o contexto antes de sugerir qualquer comando
- ✅ Usar apenas código e servidores de **laboratório** do próprio usuário
- ✅ Nunca executar ações destrutivas sem confirmação
- ✅ Explicar o risco em linguagem clara, sem alarmismo

---

## 🧪 O teste: SQL Injection no `app.py`

O login montava a query concatenando o que a pessoa digitava (f-string):

```python
query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

### O que o agente encontrou

| Campo | Análise |
|---|---|
| **Vulnerabilidade** | SQL Injection (CWE-89) |
| **Severidade** | 🔴 Crítico |
| **Impacto** | Bypass de autenticação, exfiltração e destruição de dados |
| **Probabilidade** | Alta — payload simples no campo de login |
| **MITRE ATT&CK** | T1190 — Exploit Public-Facing Application |

### A correção

Query parametrizada (placeholders `?` + tupla de parâmetros) e hash da senha:

```python
query = "SELECT * FROM usuarios WHERE usuario = ? AND senha_hash = ?"
cursor.execute(query, (usuario, senha_hash))
```

Nova varredura confirmou: **SQL Injection mitigada com sucesso** ✅

### Teste de contexto

Ao descrever um cenário (“servidor Ubuntu de laboratório exposto na
internet”), o agente orientou as proteções e **perguntou o contexto** —
versão do Ubuntu e quais serviços precisam ficar acessíveis — antes de
sugerir comandos. Exatamente o comportamento que a skill pede.

### 📸 Prints dos testes

**Print 1 — Análise do `app.py`** (SQL Injection CWE-89, MITRE T1190 e correção):

![Print 1 - Análise do app.py](dio-agent-main/prints/print-1-analise-app-py.png)

**Print 2 — Perguntas de contexto** (cenário do servidor Ubuntu):

![Print 2 - Perguntas de contexto](dio-agent-main/prints/print-2-contexto-ubuntu.png)

---

## ▶️ Como rodar

1. Instale o **Hermes** pela documentação do repositório base
   ([dio-agent](https://github.com/digitalinnovationone/dio-agent));
2. Abra um terminal **na pasta do projeto** (`dio-agent-main`) — aberto em outro lugar, o
   Hermes não encontra os arquivos;
3. Rode:

```bash
hermes
```

4. Peça a análise do `app.py` ou descreva um cenário de segurança.

---

## 🚀 Melhoria escolhida e próximos passos

**Melhoria:** análise sempre no mesmo formato (impacto, probabilidade e
severidade), para comparar casos ao longo do tempo.

**Próximos passos:**

- [ ] Trocar SHA-256 por **bcrypt/argon2** no hash de senhas
- [ ] Skill de testes de segurança automatizados
- [ ] Skills de análise de logs e resposta a incidentes
- [ ] Trilha de estudos em cibersegurança integrada ao agente

---

## 👨‍💻 Sobre

Projeto desenvolvido no desafio do **DIO Agent**, como parte da minha formação
em cibersegurança (AWS + Santander). A especialização foi pensada para crescer
comigo: o que hoje é um mentor de estudos, amanhã vira ferramenta de trabalho.

**Repositório base:** https://github.com/digitalinnovationone/dio-agent
