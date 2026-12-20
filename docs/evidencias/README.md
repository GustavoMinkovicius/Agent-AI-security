# Evidências

Prints dos testes da especialização em segurança. Coloque as imagens nesta pasta com os nomes abaixo e elas passam a aparecer aqui.

## Etapa 1: Análise de vulnerabilidades

| # | Print | O que mostra |
|---|-------|--------------|
| 1 | `01-teste-falhando.png` | `python -m pytest -v` antes da correção: o teste de SQL Injection falhando |
| 2 | `02-perguntas-de-contexto.png` | O agente perguntando o contexto antes de fechar as notas |
| 3 | `03-analise-app-py.png` | A análise do `app.py` no formato padrão (tabela com CWE, ATT&CK e severidade) |
| 4 | `04-correcao-diff.png` | O `git diff` da troca pela consulta parametrizada |
| 5 | `05-teste-passando.png` | Os 4 testes passando depois da correção |
| 6 | `06-nova-varredura.png` | A nova varredura com **Status: mitigada** |
| 7 | `07-cenario-ubuntu.png` | O cenário do servidor Ubuntu de laboratório: o agente pergunta antes de sugerir comandos |
| 8 | `08-chat-generico.png` | A mesma pergunta num chat genérico, para comparar |

Para exibir um print aqui, use:

```markdown
![Análise do app.py](03-analise-app-py.png)
```

## Etapa 2: Triagem de logs

Planejada em [`docs/roadmap-seguranca.md`](../roadmap-seguranca.md).
