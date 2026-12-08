# 🛡️ DIO Agent — Especialização em Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um **mentor de cibersegurança defensiva e AppSec**, que pergunta o contexto antes de agir, avalia risco de forma padronizada e orienta a correção passo a passo.

O **DIO Agent** é um agente de IA criado para acompanhar estudantes na plataforma da [DIO](https://dio.me). Neste projeto, o agente foi especializado — **apenas com arquivos em Markdown, sem treinar nenhum modelo** — para conduzir análises de vulnerabilidades como um profissional de segurança faria.

---

## 🎯 Especialização e por que foi criada

Um chat genérico costuma responder rápido com comandos soltos ou código pronto, sem perguntar se o sistema é de laboratório ou produção, quais serviços estão expostos ou qual é o impacto real.

Com esta especialização em **Cibersegurança Defensiva**, o agente passa a:

1. **Investigar o contexto antes de sugerir comandos** (especialmente em cenários de infraestrutura e servidores expostos);
2. **Avaliar risco com critérios consistentes**, relacionando vulnerabilidade, ameaça, tríade **CIA** (Confidencialidade, Integridade e Disponibilidade), **OWASP** e **MITRE ATT&CK**;
3. **Orientar a correção e a validação**, garantindo que o estudante entenda o porquê da mitigação (ex.: troca de SQL concatenado por consulta parametrizada) e valide o resultado após corrigir.

---

## ⭐ Melhoria escolhida

Além de reproduzir o fluxo base do desafio, foram implementadas duas evoluções integradas:

1. **Formato padronizado de análise de risco:** toda análise concluída pela skill `vulnerability-analysis` sai em um relatório padrão contendo **Cenário/Alvo**, **Vulnerabilidade**, **Referência (OWASP / MITRE ATT&CK)**, **Tríade CIA afetada**, **Impacto**, **Probabilidade**, **Severidade** (calculada por matriz qualitativa em `agent/knowledge/security-basics.md`), **Recomendação defensiva** e **Como validar a correção**. Isso permite comparar diferentes falhas de forma objetiva.
2. **Cenários extras de laboratório:** além do laboratório de SQL Injection (`labs/app_vulnerable.py` e `labs/app.py`), foi adicionado um guia de testes (`labs/cenario-servidor-ubuntu.md`) cobrindo **servidor Ubuntu de laboratório exposto** e **configuração insegura de container/segredos**.

---

## 📂 Arquivos criados e alterados

| Tipo | Caminho | O que faz |
|------|---------|-----------|
| **Skill (instruções)** | [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Roteiro passo a passo para o agente coletar contexto, avaliar Impacto/Probabilidade/Severidade no formato padrão e orientar a mitigação |
| **Skill (documentação)** | [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Explica para pessoas como a skill funciona, quando é acionada e o padrão de saída |
| **Conhecimento** | [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Define vulnerabilidade, ameaça, risco, tríade CIA, matriz Impacto × Probabilidade e boas práticas defensivas |
| **Persona** | [agent/persona.md](agent/persona.md) | Acrescenta a postura de mentor de cibersegurança 100% defensiva |
| **Definição central** | [AGENTS.md](AGENTS.md) | Registra `security-basics.md`, adiciona a skill na tabela oficial e define limites éticos de segurança |
| **Laboratório (vulnerável)** | [labs/app_vulnerable.py](labs/app_vulnerable.py) | Login didático em Python/SQLite com concatenação de SQL (SQL Injection) para teste inicial |
| **Laboratório (corrigido)** | [labs/app.py](labs/app.py) | Versão mitigada com consulta parametrizada e hash de senha PBKDF2-HMAC-SHA256 |
| **Testes do laboratório** | [labs/test_lab.py](labs/test_lab.py) | Testes automatizados em `unittest` comparando o comportamento vulnerável e o seguro |
| **Cenários extras** | [labs/cenario-servidor-ubuntu.md](labs/cenario-servidor-ubuntu.md) | Prompts e critérios de validação para servidor Ubuntu exposto e configuração insegura |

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

> ⚠️ **Atenção ao rodar no Hermes (ou via terminal):** abra o terminal **dentro da pasta raiz do projeto** (onde fica o `AGENTS.md`) antes de iniciar o `hermes`. Se rodar em outro diretório, o harness não lerá a persona, o conhecimento nem as skills do repositório.

```bash
cd dio-agent-cybersecurity
hermes
```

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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análise defensiva de código, servidor ou configuração com Impacto, Probabilidade e Severidade | "Analise o labs/app_vulnerable.py como especialista em AppSec." |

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

**🛡️ Análise de vulnerabilidades (AppSec / Infraestrutura)**

```
Como especialista em AppSec, analise o arquivo labs/app_vulnerable.py.
Quero entender qual é a falha de segurança, como ela pode ser explorada conceitualmente,
qual técnica do MITRE ATT&CK se aplica e como corrigir de forma segura.
```

---

## 🧪 Roteiro de testes e evidências (Laboratório)

Todos os testes usam exclusivamente código local e cenários de laboratório descritos em [labs/cenario-servidor-ubuntu.md](labs/cenario-servidor-ubuntu.md):

1. **Análise inicial do código vulnerável:** peça ao agente no Hermes para revisar `labs/app_vulnerable.py`.
2. **Validação da mitigação:** peça uma nova varredura em `labs/app.py` (com consulta parametrizada) e confirme a mitigação; rodando `python -m unittest discover -s labs -v`, comprova-se que os 5 testes passam e o bypass de SQL Injection falha na versão segura.
3. **Pergunta de contexto em infraestrutura:** envie o cenário do servidor Ubuntu de laboratório exposto na internet e confirme que o agente pergunta o contexto antes de sugerir qualquer comando.

### 📸 Evidências (Prints dos testes no Hermes)

**1. Ambiente configurado no VS Code com Hermes rodando na pasta do projeto**

![Hermes no VS Code](docs/images/01-hermes-vscode-setup.png)

**2. Análise do `labs/app_vulnerable.py` (SQL Injection, OWASP A03, MITRE ATT&CK T1190 e formato padronizado)**

![Análise do código vulnerável](docs/images/02-analise-app-vulnerable.jpg)

**3. Nova revisão em `labs/app.py` confirmando mitigação + execução dos 5 testes automatizados**

![Validação da correção e testes](docs/images/03-validacao-app-seguro.jpg)

**4. Servidor Ubuntu exposto: skill carregada (`Read SKILL.md`) e perguntas de contexto antes de qualquer comando**

![Perguntas de contexto no cenário Ubuntu](docs/images/04-ubuntu-perguntas-contexto.jpg)

**5. Continuação da conversa no cenário Ubuntu: validação de credenciais e plano defensivo final**

![Plano defensivo final do servidor Ubuntu](docs/images/05-ubuntu-plano-defensivo.png)

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-cybersecurity/
├── README.md                              Este guia
├── AGENTS.md                              Definição do agente (lida pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── persona.md                         A personalidade e postura defensiva do agente
│   └── knowledge/
│       ├── dio-platform.md                O que é a DIO e como funciona
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de cibersegurança e matriz de risco
├── labs/
│   ├── app_vulnerable.py                  Laboratório vulnerável (SQL Injection)
│   ├── app.py                             Laboratório corrigido (consulta parametrizada + hash)
│   ├── test_lab.py                        Testes comparativos entre versão vulnerável e segura
│   └── cenario-servidor-ubuntu.md         Roteiro de testes (AppSec, Ubuntu e configuração insegura)
├── skills/
│   ├── README.md                          Como criar novas skills
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                       Roteiro da skill de análise de vulnerabilidades
│   │   └── README.md                      Documentação humana da skill
│   └── web-search/SKILL.md
└── docs/
    ├── glossary.md                        Glossário de termos
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    └── images/                            Prints dos testes no Hermes (evidências)
        ├── 01-hermes-vscode-setup.png
        ├── 02-analise-app-vulnerable.jpg
        ├── 03-validacao-app-seguro.jpg
        ├── 04-ubuntu-perguntas-contexto.jpg
        └── 05-ubuntu-plano-defensivo.png
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
