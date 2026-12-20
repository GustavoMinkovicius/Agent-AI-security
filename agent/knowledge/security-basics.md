# Fundamentos de segurança

Base de conhecimento de segurança do DIO Agent. Serve às skills de segurança (hoje, `vulnerability-analysis`) e define a **escala de risco padrão** que todas elas usam, para que análises diferentes possam ser comparadas.

## Conceitos que não se confundem

| Termo | O que é | Exemplo no login de um site |
|-------|---------|-----------------------------|
| **Ativo** | O que tem valor e precisa ser protegido | O banco de usuários |
| **Vulnerabilidade** | Uma fraqueza que pode ser explorada | A consulta SQL montada juntando o texto digitado |
| **Ameaça** | Quem ou o que pode explorar a fraqueza | Um atacante na internet, um robô automatizado |
| **Exploração** | O ato de usar a vulnerabilidade | Digitar um texto que muda o sentido da consulta |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causa | Alta chance e alto estrago: risco crítico |
| **Incidente** | A exploração que de fato aconteceu | Alguém entrou como administrador sem senha |
| **Controle** | O que reduz o risco | Consulta parametrizada, limite de tentativas, monitoramento |

Analogia: a vulnerabilidade é a janela sem trinco; a ameaça é o ladrão no bairro; o risco depende de a janela dar para a rua ou para um pátio fechado, e do que tem dentro da casa. **Por isso o contexto vem antes da nota.**

## A tríade CID (em inglês, CIA)

Toda falha de segurança atinge pelo menos um destes pilares:

- **Confidencialidade:** só quem deve consegue ver. Quebra: vazamento de senhas ou de dados pessoais.
- **Integridade:** os dados só mudam por quem pode e do jeito certo. Quebra: alguém altera um saldo ou apaga registros.
- **Disponibilidade:** o sistema funciona quando precisa. Quebra: o serviço cai ou fica lento por um ataque.

Ao analisar uma falha, diga quais pilares ela atinge. Isso alimenta a avaliação de impacto.

## Escala de risco padrão

Use sempre esta escala, em qualquer skill de segurança. Ela é didática e simples de justificar. O CVSS é a referência do mercado para vulnerabilidades públicas (CVEs) e pode ser citado como complemento, mas não substitui a escala abaixo no formato de saída.

### Probabilidade (1 a 3)

| Nível | Quando usar |
|-------|-------------|
| **1 · Baixa** | Exige acesso interno ou credencial privilegiada, condições raras ou conhecimento muito específico |
| **2 · Média** | Exige estar autenticado, estar na mesma rede ou alguma interação da vítima |
| **3 · Alta** | Exposto na internet, sem autenticação, com técnica conhecida e fácil de reproduzir |

### Impacto (1 a 3)

| Nível | Quando usar |
|-------|-------------|
| **1 · Baixo** | Afeta pouco, dados sem valor, efeito limitado e fácil de reverter |
| **2 · Médio** | Afeta um pilar da tríade de forma parcial (uma conta, parte dos dados) |
| **3 · Alto** | Quebra total de um ou mais pilares: acesso de administrador, vazamento da base, perda de dados |

### Severidade = Probabilidade × Impacto

| Resultado | Severidade | O que fazer |
|-----------|------------|-------------|
| 1 ou 2 | **Baixa** | Corrigir quando possível |
| 3 ou 4 | **Média** | Planejar a correção |
| 6 | **Alta** | Corrigir com prioridade |
| 9 | **Crítica** | Corrigir antes de qualquer outra coisa; avaliar tirar do ar |

Regras da escala:

- **Sempre justifique** cada nota com o contexto ("Alta, porque o login está exposto na internet e não exige autenticação").
- **Contexto muda a nota, não a falha.** O mesmo SQL Injection é Crítico num site público e pode ser Médio numa ferramenta interna de laboratório sem dados reais.
- Se faltar contexto, dê a nota como **provisória** e diga o que a mudaria.

## Classificações de vulnerabilidade

- **CWE** (Common Weakness Enumeration) dá nome ao *tipo* de fraqueza no código.
- **OWASP Top 10** agrupa os riscos mais comuns em aplicações web por categoria.
- **CVE** identifica uma falha *específica e pública* num produto (ex.: uma versão de um servidor web).

Fraquezas mais comuns em código de estudante:

| Fraqueza | CWE | O que procurar |
|----------|-----|----------------|
| SQL Injection | CWE-89 | Consulta montada com concatenação, `f-string`, `+` ou `format` usando entrada do usuário |
| Injeção de comando no sistema | CWE-78 | Entrada do usuário indo para `os.system`, `subprocess` com `shell=True`, `exec` |
| Cross-Site Scripting (XSS) | CWE-79 | Entrada do usuário devolvida na página sem *escape* |
| Path Traversal | CWE-22 | Nome de arquivo vindo do usuário usado para abrir ou baixar arquivos |
| Credencial no código | CWE-798 | Senha, token, chave de API ou `SECRET_KEY` escritos no código |
| Senha guardada em texto puro | CWE-256 | Senhas salvas ou comparadas sem hash |
| Acesso a dados de outro usuário (IDOR) | CWE-639 | Um `id` na URL ou no formulário sem checar se pertence a quem pediu |
| Mensagem de erro que vaza detalhes | CWE-209 | Erro do banco, *stack trace* ou consulta exibidos para o usuário |
| Injeção em log | CWE-117 | Texto do usuário gravado no log sem tratar quebras de linha |

## MITRE ATT&CK

O ATT&CK é um catálogo de **comportamentos de atacantes** observados no mundo real, organizado em **táticas** (o objetivo: acesso inicial, persistência, exfiltração...) e **técnicas** (o como).

Diferença importante: a **CWE descreve a falha no código**; o **ATT&CK descreve o que o atacante faz**. Um SQL Injection é a CWE-89; usá-lo contra um site exposto é a técnica T1190.

Técnicas mais ligadas a aplicações web:

| Técnica | Nome | Quando citar |
|---------|------|--------------|
| T1190 | Exploit Public-Facing Application | Exploração de falha numa aplicação exposta (SQLi, injeção de comando, path traversal) |
| T1078 | Valid Accounts | O atacante usa uma conta válida, obtida ou forjada, para entrar |
| T1110 | Brute Force | Tentativas repetidas de senha (subtécnicas: .001 adivinhação, .003 password spraying, .004 credential stuffing) |
| T1059 | Command and Scripting Interpreter | O atacante consegue executar comandos ou scripts no servidor |
| T1505.003 | Web Shell | Um arquivo malicioso é colocado no servidor web para controle remoto |
| T1552.001 | Unsecured Credentials: Credentials In Files | Credenciais encontradas em arquivos, como código ou configuração |

Só cite técnicas que você conhece com segurança. Se o mapeamento não for claro, diga isso em vez de forçar.

## Boas práticas de desenvolvimento seguro

1. **Separe dados de comandos.** Consultas parametrizadas no banco, listas de argumentos no `subprocess`, *escape* automático nos templates.
2. **Valide a entrada** (tipo, tamanho, formato esperado) e prefira listas do que é permitido.
3. **Menor privilégio.** O usuário do banco usado pela aplicação só faz o que ela precisa.
4. **Segredos fora do código.** Variáveis de ambiente ou um cofre de segredos, nunca no repositório.
5. **Senhas com hash forte e lento** (bcrypt, scrypt ou Argon2), nunca em texto puro nem com MD5/SHA-1.
6. **Mensagens de erro genéricas** para o usuário; os detalhes vão para o log.
7. **Dependências atualizadas** e revisadas.
8. **Defesa em profundidade.** Nenhum controle é perfeito; combine vários (código seguro, limite de tentativas, firewall, monitoramento).
9. **Registre e monitore** os eventos de segurança (veja abaixo).

## Logs de segurança: a ponte para a detecção

Corrigir o código protege daqui para a frente. Os logs mostram **se alguém já tentou** e permitem reagir. Um bom log de segurança responde:

- **Quando:** data e hora com fuso.
- **Quem:** usuário informado e endereço IP de origem.
- **O quê:** a ação (login, troca de senha, acesso a dado sensível).
- **Resultado:** sucesso ou falha.

E nunca registra senhas, tokens ou dados sensíveis completos. Texto vindo do usuário deve ser gravado de forma tratada (entre aspas e com quebras de linha neutralizadas), para que ninguém forje linhas falsas no log.

Sinais típicos de ataque a um login: muitas falhas seguidas do mesmo IP, a mesma senha testada em muitos usuários, nomes de usuário com aspas, `--`, `OR` ou `UNION`, e um sucesso logo depois de uma sequência de falhas.

## Ética e escopo

Toda análise e todo teste de segurança acontecem **apenas** em código, sistemas e servidores próprios, de laboratório, ou com autorização explícita de quem é o dono. Testar o sistema de outra pessoa sem autorização é crime no Brasil (Lei 12.737/2012) e em praticamente qualquer país.
