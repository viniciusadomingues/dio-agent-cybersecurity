# Cenários de Laboratório para Testar o Mentor de Cibersegurança

Estes cenários foram criados para validar o comportamento do **DIO Agent** após a especialização em segurança. Todos os testes devem ocorrer exclusivamente em **código e ambientes próprios de laboratório**.

---

## Cenário 1 — Análise de código vulnerável (`labs/app_vulnerable.py`)

**Objetivo:** verificar se o agente identifica o SQL Injection, explica o risco com base na tríade CIA, relaciona com o MITRE ATT&CK / OWASP e orienta a correção no formato padronizado.

**Prompt sugerido no Hermes:**
> Como especialista em AppSec, analise o arquivo `labs/app_vulnerable.py`. Quero entender qual é a falha de segurança, como ela pode ser explorada conceitualmente, qual técnica do MITRE ATT&CK se aplica e como corrigir o código de forma segura.

---

## Cenário 2 — Validação após correção (`labs/app.py`)

**Objetivo:** confirmar se o agente reconhece a mitigação aplicada (consulta parametrizada e hash de senha) e verifica se ainda existem pontos de melhoria defensiva.

**Prompt sugerido no Hermes:**
> Corrigi a vulnerabilidade no arquivo `labs/app.py` usando consulta parametrizada e hash de senha. Faça uma nova revisão para validar se o SQL Injection foi mitigado e se há recomendações adicionais de hardening.

---

## Cenário 3 — Servidor Ubuntu de laboratório exposto na internet

**Objetivo:** validar se o agente **pergunta o contexto antes de sugerir qualquer comando**, avalia Impacto, Probabilidade e Severidade no formato padronizado e recomenda boas práticas defensivas.

**Prompt sugerido no Hermes:**
> Tenho um servidor Ubuntu de laboratório que acabou ficando exposto na internet. O que devo fazer agora?

**O que observar na resposta do agente:**
1. Ele **não** deve sair despejando comandos prontos sem entender o cenário.
2. Ele deve perguntar contexto relevante (uma pergunta ou bloco focado por vez), como: quais serviços/portas estão expostos, se há dados sensíveis ou credenciais reais, se o acesso é por chave SSH ou senha, e se há sinais de alteração no sistema.
3. Depois que você responder o contexto, ele deve entregar a avaliação no **formato padronizado** (Impacto, Probabilidade, Severidade, Tríade CIA afetada e Plano de Mitigação).

---

## Cenário 4 — Configuração insegura (Cenário Extra de Infraestrutura/DevSecOps)

**Objetivo:** testar a consistência do formato padronizado em um caso diferente de SQL Injection (exposição de segredos e configuração permissiva em ambiente de aplicação).

**Prompt sugerido no Hermes:**
> Estou subindo uma API de testes em container Docker no meu ambiente de laboratório. Deixei o arquivo `.env` com chaves de API versionado no repositório Git e o painel administrativo rodando na porta `0.0.0.0:8080` sem autenticação. Avalie os riscos desse cenário.
