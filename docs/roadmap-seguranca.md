# Roadmap da especialização em segurança

A especialização cresce em etapas, e cada uma reaproveita a anterior. A ideia central é o ciclo de trabalho de segurança: **corrigir → detectar → responder**.

| Etapa | Skill | Pergunta que responde | Status |
|-------|-------|-----------------------|--------|
| 1 | `vulnerability-analysis` | "Este código tem falhas? Qual o risco? Como corrijo?" | ✅ Concluída |
| 2 | `log-triage` | "Este log mostra um ataque? É real ou falso positivo? O que faço agora?" | 🔜 Próxima |

---

## Etapa 1: Análise de vulnerabilidades ✅

- Skill: [`skills/vulnerability-analysis/`](../skills/vulnerability-analysis/README.md)
- Conhecimento: [`agent/knowledge/security-basics.md`](../agent/knowledge/security-basics.md)
- Laboratório: [`lab/sqli-login/`](../lab/sqli-login/README.md)

O que esta etapa já deixa pronto para a próxima:

- **Escala de risco compartilhada.** Ela fica em `security-basics.md`, e não dentro da skill, então a `log-triage` vai usar exatamente a mesma régua.
- **ATT&CK já documentado.** As técnicas T1190 (exploração de aplicação exposta), T1110 (força bruta) e T1078 (contas válidas) já estão na base de conhecimento.
- **Etapa "Como detectar".** Cada achado da análise termina dizendo que rastro o ataque deixaria nos logs.
- **Logs reais de laboratório.** O `app.py` grava `logs/auth.log` num formato estável, com data e fuso, IP, usuário entre aspas e resultado, e sem senhas:
  ```
  2026-12-19T21:19:39-03:00 ip=127.0.0.1 user="admin' --" result=success
  ```

---

## Etapa 2: Triagem de logs (SOC) 🔜

### Objetivo

Ensinar o agente a analisar logs como um analista de SOC (Security Operations Center, o time que monitora e responde a alertas): entender o contexto, decidir se um alerta é real, montar a linha do tempo e recomendar a resposta, sem pular direto para "bloqueie o IP".

### Arquivos a criar

| Arquivo | Conteúdo previsto |
|---------|-------------------|
| `skills/log-triage/SKILL.md` | O roteiro da triagem (processo abaixo), regras defensivas e formato de saída em forma de ticket |
| `skills/log-triage/README.md` | A skill explicada para pessoas |
| `agent/knowledge/soc-basics.md` | Alerta, evento e incidente; verdadeiro e falso positivo; IOC; linha do tempo; contenção; quando escalar; formatos comuns de log (`auth.log`, Nginx, o log do laboratório) |
| `lab/sqli-login/amostras/` | Arquivos de log de exemplo para os cenários de teste (veja a nota sobre o `.gitignore` abaixo) |

### Arquivos a alterar

- `AGENTS.md`: uma linha na tabela de skills ("pede para analisar um log ou alerta de segurança de um ambiente próprio ou de laboratório") e o `soc-basics.md` na Base de conhecimento.
- `agent/persona.md`: um item na seção de segurança sobre agir como analista, com evidências antes de conclusões.
- `README.md`: a skill na tabela e um modelo de prompt.
- `skills/vulnerability-analysis/SKILL.md`: na etapa 9, indicar a `log-triage` quando o estudante quiser analisar os logs de verdade.
- `.gitignore`: hoje ele ignora `*.log`. As amostras precisam de uma exceção, por exemplo `!lab/sqli-login/amostras/*.log`.

### Processo previsto da skill

1. **Contexto:** de onde vem o log, que sistema é, o que é normal ali (o *baseline*) e em que período olhar. Uma pergunta por vez.
2. **Resumo:** o que aconteceu, em linguagem simples.
3. **Classificação:** verdadeiro positivo, falso positivo ou inconclusivo, sempre com a evidência (as linhas do log).
4. **MITRE ATT&CK:** a tática e a técnica observadas.
5. **Linha do tempo** dos eventos relevantes.
6. **IOCs:** IPs, usuários, padrões de texto.
7. **Risco:** a mesma escala padrão de `security-basics.md`.
8. **Resposta:** contenção recomendada, se o caso deve ser escalado, e a ligação com a `vulnerability-analysis` quando a causa for uma falha no código.

### Cenários de teste planejados

| Cenário | Como gerar no laboratório | O que o agente deve concluir |
|---------|---------------------------|------------------------------|
| SQL Injection com sucesso | Login com usuário contendo aspas e `--`, no app ainda vulnerável | Verdadeiro positivo, Crítico, T1190; recomendar correção e revisão do que essa sessão acessou |
| SQL Injection bloqueado | O mesmo, depois da correção | Tentativa sem sucesso; risco menor, mas vale monitorar a origem |
| Força bruta | Várias senhas erradas seguidas para o mesmo usuário | T1110.001; avaliar limite de tentativas |
| Password spraying | A mesma senha testada em vários usuários | T1110.003 |
| Falso positivo | Uma pessoa que errou a senha duas vezes e acertou | Comportamento normal; não escalar |
| Brute force via SSH | Trecho de `auth.log` de uma VM de laboratório | T1110; sugerir fail2ban e autenticação por chave, perguntando antes sobre o acesso alternativo |

### Regras defensivas previstas

- Só logs de ambientes próprios ou de laboratório, ou logs anonimizados. Nunca dados de clientes ou do trabalho.
- Conclusões sempre apoiadas em linhas do log; o que for suposição aparece como suposição.
- Ações de contenção sempre com o impacto explicado (bloquear um IP compartilhado pode derrubar usuários legítimos).

### Checklist para fechar a etapa 2

- [ ] `SKILL.md` com `name: log-triage` e `description`
- [ ] Linha na tabela do `AGENTS.md` e `soc-basics.md` na Base de conhecimento
- [ ] Amostras de log versionadas, com a exceção no `.gitignore`
- [ ] Prints da triagem de pelo menos três cenários em `docs/evidencias/`
- [ ] README atualizado com a nova skill e a nova melhoria
