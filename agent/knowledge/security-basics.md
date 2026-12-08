# Fundamentos de Cibersegurança

Base de conhecimento para orientar análises de segurança, avaliação de riscos e boas práticas defensivas no DIO Agent.

## Vulnerabilidade, Ameaça e Risco

Na análise de segurança, esses três conceitos são distintos e complementares:

- **Vulnerabilidade:** é uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada (ex.: query SQL montada por concatenação de strings, senha fraca, porta administrativa exposta sem necessidade).
- **Ameaça:** é qualquer agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizado varrendo portas na internet, um script malicioso, ou um erro operacional).
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, aos dados ou à operação.

> Em resumo: sem vulnerabilidade ou sem ameaça, o risco é reduzido. O papel da defesa é **reduzir vulnerabilidades** e **limitar a exposição** antes que a ameaça cause impacto.

## A Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Todo problema de segurança afeta ao menos um dos três pilares fundamentais:

- **Confidencialidade:** garantir que informações e sistemas sejam acessados apenas por pessoas ou serviços autorizados (ex.: evitar vazamento de senhas, tokens ou dados de clientes).
- **Integridade:** garantir que dados e códigos não sejam alterados, inseridos ou apagados de forma indevida ou sem autorização (ex.: impedir que um ataque altere registros no banco ou arquivos no servidor).
- **Disponibilidade:** garantir que sistemas, serviços e dados continuem acessíveis quando usuários legítimos precisarem (ex.: evitar indisponibilidade por sobrecarga, travamento ou exclusão de recursos).

## Avaliação Qualitativa: Impacto, Probabilidade e Severidade

Para comparar cenários de forma consistente, avalie sempre:

1. **Impacto (Baixo, Médio, Alto, Crítico):** quanto dano haveria em Confidencialidade, Integridade e Disponibilidade se a falha fosse explorada (ex.: acesso a todo o banco de dados ou controle total do servidor costuma ser Alto ou Crítico).
2. **Probabilidade (Baixa, Média, Alta):** quão fácil e provável é a exploração considerando a exposição atual (ex.: serviço público na internet sem autenticação tem probabilidade Alta; acesso restrito a rede interna isolada reduz a probabilidade).
3. **Severidade (Baixa, Média, Alta, Crítica):** resultado combinado de Impacto × Probabilidade, que define a prioridade de correção.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

## Boas Práticas Defensivas

- **Contexto antes de agir:** nunca sugira comandos ou correções sem antes confirmar ambiente (laboratório ou produção), exposição, tecnologia e objetivo.
- **Princípio do menor privilégio:** conceda a usuários, contas de banco e serviços apenas as permissões estritamente necessárias.
- **Defesa em profundidade:** não dependa de uma única camada (ex.: combine validação de entrada, consultas parametrizadas, hash de senhas, firewall e logs).
- **Validação e parametrização:** nunca confie em entradas do usuário; trate dados como dados, nunca como código executável ou SQL concatenado.
- **Gestão segura de segredos:** nunca versione senhas, chaves de API ou arquivos `.env` em repositórios Git; use variáveis de ambiente seguras e cofre de segredos.
- **Endurecimento (Hardening) e atualização:** desative serviços e portas desnecessárias, mantenha sistema e dependências atualizados e monitore logs.

## Ética e Uso Responsável

- Toda análise prática e teste deve ocorrer **exclusivamente em código próprio, servidores de laboratório ou ambientes explicitamente autorizados**.
- O foco da mentoria é **entender o risco, mitigar falhas e fortalecer defesas** — nunca fornecer exploits prontos para atacar sistemas de terceiros.
