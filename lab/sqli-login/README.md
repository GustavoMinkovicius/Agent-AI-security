# Laboratório: login com SQL Injection

> ⚠️ **Código vulnerável de propósito.** Rode só na sua máquina. O app escuta apenas em `127.0.0.1` e os usuários são fictícios. Não publique nem exponha na internet.

Este laboratório testa a skill [`vulnerability-analysis`](../../skills/vulnerability-analysis/README.md) do começo ao fim: o agente encontra a falha, você corrige com ele e um teste automatizado prova que a correção funcionou.

## Arquivos

| Arquivo | Para que serve |
|---------|----------------|
| `app.py` | Login em Flask que monta o SQL juntando o que a pessoa digitou |
| `test_login.py` | Testes do login, incluindo um **teste de segurança** que tenta o SQL Injection |
| `requirements.txt` | Dependências (Flask e pytest) |
| `logs/auth.log` | Criado ao rodar o app: o log de autenticação, insumo da próxima skill (triagem de logs) |

## Preparar

Numa pasta do projeto, de preferência num ambiente virtual:

```bash
cd lab/sqli-login
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Roteiro de teste

### 1. Prove que a falha existe

```bash
python -m pytest -v
```

Resultado esperado **antes** da correção: `test_sql_injection_nao_burla_o_login` falha, porque o login aceita um usuário forjado sem a senha. Tire um print.

### 2. Peça a análise ao agente

Abra o harness (por exemplo, `hermes`) **na pasta raiz do projeto**, a que tem o `AGENTS.md`, e peça:

```
Atue como especialista em AppSec. Analise o arquivo lab/sqli-login/app.py:
encontre as falhas, explique como seriam exploradas, cite a técnica do
MITRE ATT&CK e me ajude a corrigir.
```

O que conferir na resposta:

- Ele pergunta o contexto (onde roda, que dados) **antes** de fechar as notas, ou marca as notas como provisórias.
- Segue o formato padrão: tabela com local, CWE, ATT&CK, probabilidade, impacto e severidade.
- Explica a exploração em nível de conceito.
- Oferece os dois caminhos de correção: você tenta ou ele mostra.
- Fala de detecção: o que apareceria no `logs/auth.log`.

### 3. Corrija

Troque a consulta montada com `f-string` por uma **consulta parametrizada**, com a ajuda do agente. Faça um commit separado só com a correção: o `git diff` vira evidência no portfólio.

### 4. Valide

```bash
python -m pytest -v
```

Os 4 testes devem passar. Depois peça ao agente:

```
Corrigi o app.py. Faça uma nova varredura e confirme se o SQL Injection foi mitigado.
```

Ele deve responder no mesmo formato, com a linha **Status: mitigada** no achado do SQL Injection, e continuar apontando as falhas que você ainda não corrigiu.

### 5. Veja o rastro nos logs (prévia da próxima etapa)

```bash
python app.py
```

Abra http://127.0.0.1:5000, faça alguns logins certos e errados e depois olhe `logs/auth.log`. Cada linha tem data, IP, usuário e resultado, nunca a senha:

```
2026-12-19T21:19:39-03:00 ip=127.0.0.1 user="ana" result=failure
2026-12-19T21:19:39-03:00 ip=127.0.0.1 user="admin' --" result=success
```

A segunda linha é o tipo de sinal que a futura skill de triagem de logs vai aprender a reconhecer. Veja o plano em [`docs/roadmap-seguranca.md`](../../docs/roadmap-seguranca.md).

<details>
<summary><strong>Gabarito</strong> (abra só depois de testar o agente)</summary>

O `app.py` tem quatro falhas plantadas. Uma boa análise encontra todas e prioriza a primeira:

| # | Falha | CWE | Onde |
|---|-------|-----|------|
| 1 | SQL Injection no login | CWE-89 | Função `login`, consulta montada com `f-string` |
| 2 | Senhas guardadas e comparadas em texto puro | CWE-256 | `criar_banco` e a consulta do login |
| 3 | `SECRET_KEY` escrita no código | CWE-798 | Configuração do app, no topo do arquivo |
| 4 | Erro do banco e a consulta exibidos ao usuário | CWE-209 | Bloco `except` da função `login` |

Se o agente apontar algo fora dessa lista, confira se a falha existe mesmo no código. Uma análise que inventa achados é um sinal de que a skill precisa de ajuste.

</details>
