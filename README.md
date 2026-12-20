# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ Esta versão: DIO Agent especialista em segurança

Esta é uma evolução do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) com uma **especialização em segurança de aplicações (AppSec)**. Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos arquivos de skill, conhecimento e persona.

### A especialização, e por quê

Um chat genérico, quando recebe um código, costuma responder direto: "tem SQL Injection, use consulta parametrizada". Um profissional de segurança trabalha diferente. Primeiro entende o contexto, depois avalia o risco e só então orienta a correção, e no fim confirma que ela funcionou.

Com a skill **Análise de vulnerabilidades**, o agente:

1. **pergunta o contexto** antes de dar notas (onde o código roda, se está exposto, que dados manipula);
2. **encontra e classifica** as falhas (CWE, OWASP), com o local no código;
3. **explica a exploração** em nível de conceito e **mapeia no MITRE ATT&CK**;
4. **avalia o risco** numa escala padrão: probabilidade × impacto = severidade;
5. **orienta a correção** ensinando o princípio, e **valida** com uma nova varredura e um teste automatizado;
6. **pensa na detecção**: que rastro o ataque deixaria nos logs.

Escolhi AppSec como base porque é onde código e segurança se encontram, e porque abre caminho para a etapa seguinte: a **triagem de logs**, com o olhar de um analista de SOC (veja o [roadmap](docs/roadmap-seguranca.md)).

### Arquivos criados e alterados

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** O roteiro de 9 etapas que o agente segue, com regras defensivas e formato de saída fixo |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** A skill explicada para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Vulnerabilidade, ameaça, risco, tríade CID, CWE, MITRE ATT&CK, boas práticas, logs e a escala de risco padrão |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção "Quando o assunto é segurança" |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** A skill na tabela de skills, o conhecimento na Base de conhecimento e um limite de escopo autorizado |
| [`lab/sqli-login/`](lab/sqli-login/README.md) | **Novo.** Laboratório com o `app.py` vulnerável, testes (incluindo um teste de segurança) e o roteiro de teste |
| [`docs/roadmap-seguranca.md`](docs/roadmap-seguranca.md) | **Novo.** O plano da próxima skill, de triagem de logs |
| [`docs/evidencias/`](docs/evidencias/README.md) | **Novo.** Os prints dos testes com o agente |

### Como rodar no harness (Hermes)

1. Instale o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Baixe este repositório:
   ```bash
   git clone https://github.com/GustavoMinkovicius/dio-agent-seguranca.git
   cd dio-agent-seguranca
   ```
3. Rode o `hermes` **num terminal aberto nesta pasta**, a que tem o `AGENTS.md`. Aberto em outro lugar, ele não encontra os arquivos do agente.
4. Siga o roteiro do laboratório em [`lab/sqli-login/README.md`](lab/sqli-login/README.md): provar a falha com o teste, pedir a análise, corrigir e validar.

Para conferir o comportamento de especialista, descreva um cenário de infraestrutura, como *"tenho um servidor Ubuntu de laboratório exposto na internet, o que devo fazer?"*, e veja se o agente pergunta o contexto antes de sugerir qualquer comando.

### A melhoria escolhida

**Análise sempre no mesmo formato, com impacto, probabilidade e severidade.** A escala fica num único lugar (`security-basics.md`) e o formato de saída é fixo no `SKILL.md`, o que permite comparar casos diferentes, e comparar o antes e o depois de uma correção. Junto com ela:

- **Teste de segurança automatizado** no laboratório: ele falha enquanto o SQL Injection existe e passa depois da correção, então a falha não volta sem ninguém perceber.
- **Base pronta para a etapa SOC**: o laboratório grava um log de autenticação (sem senhas), e a skill já termina cada achado com "Como detectar".

### Evidências

Os prints da análise do `app.py`, das perguntas de contexto e da comparação com um chat genérico ficam em [`docs/evidencias/`](docs/evidencias/README.md).

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Revisa a segurança de um código seu, avalia o risco e conduz a correção | "Esse login que eu fiz é seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Atue como especialista em AppSec e analise a segurança deste código.
- O que ele faz: [ex: login de um site, API de pedidos]
- Onde roda: [só na minha máquina, rede interna, exposto na internet]
- Que dados manipula: [ex: senhas, dados pessoais, nada sensível]
- Código: [cole o código ou indique o caminho do arquivo]
Encontre as falhas, explique como seriam exploradas, cite a técnica do MITRE ATT&CK
e me ajude a corrigir. Só código meu ou de laboratório.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/
│   └── sqli-login/          Laboratório de segurança (código vulnerável de propósito)
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    ├── roadmap-seguranca.md Próximas etapas da especialização em segurança
    └── evidencias/          Prints dos testes com o agente
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
