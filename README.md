# GuardAI — Agente de mentoria em cibersegurança

> Projeto baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), especializado em análise defensiva de vulnerabilidades e segurança de aplicações (AppSec).

O GuardAI adapta o DIO Agent para atuar como mentor de cibersegurança. A proposta é compreender o contexto, explicar riscos, orientar investigação autorizada e apoiar a validação de correções.

## Objetivos
- Especializar o agente com a skill `vulnerability-analysis`.
- Acrescentar fundamentos de segurança à base de conhecimento.
- Ajustar persona e instruções centrais para análise defensiva.
- Demonstrar SQL Injection em exemplo local e a correção com consulta parametrizada.
- Documentar os cenários registrados durante a atividade.

## Como funciona
1. Entende o cenário e confirma autorização e escopo.
2. Explica a vulnerabilidade e diferencia indícios de confirmação.
3. Orienta investigação defensiva.
4. Recomenda correções seguras.
5. Propõe validação controlada.

## Estrutura principal
```text
AGENTS.md
agent/
  persona.md
  knowledge/
    security-basics.md
skills/
  vulnerability-analysis/
    SKILL.md
    README.md
examples/
  sql-injection/
    vulnerable_app.py
    app.py
    test_login.py
.agents/skills/coffee-traceability-mentor/
docs/
```
As demais skills e documentos originais do DIO Agent são preservados.

## Instalação e uso
```bash
git clone https://github.com/Maria1656/desafio-DIO-GuardAI.git
cd desafio-DIO-GuardAI
```
Abra a pasta em um harness compatível com `AGENTS.md` (por exemplo, Google Antigravity, Hermes ou Claude Code) e converse com o agente. Consulte a documentação oficial do harness para configuração.

## Demonstração: SQL Injection
A pasta `examples/sql-injection/` contém um exemplo intencionalmente vulnerável, uma versão corrigida com placeholders SQL e testes automatizados usando SQLite em memória.

Execute:
```bash
python -m unittest discover -s examples/sql-injection -p "test_*.py" -v
```
O exemplo vulnerável é exclusivamente didático. Não o exponha em rede nem o utilize em produção.

## Evidências
As anotações e capturas de tela originais da atividade estão no [Notion — Desafio Final GuardAI](https://app.notion.com/p/43b17a0ee40a80c79a89dd340852c340). Este repositório não afirma que testes não executados foram realizados.

## Projeto bônus: rastreabilidade da cafeicultura
A skill `coffee-traceability-mentor` em `.agents/skills/` é um complemento independente da atividade GuardAI. Ela apoia a aprendizagem sobre blockchain e rastreabilidade da cadeia produtiva do café. O documento de pesquisa não define ainda uma rede, linguagem ou arquitetura final; a skill orienta a avaliação de alternativas sem assumir essas decisões.

No Windows, instale a skill global no diretório Gemini indicado executando `scripts/install-coffee-skill.ps1` no PowerShell. A instalação global é local e não é feita pelo commit do GitHub.

## Segurança
Use orientações de análise apenas em sistemas próprios ou com autorização explícita. Não versionar senhas, tokens, chaves privadas ou dados sensíveis. Confirme CVEs e referências MITRE ATT&CK em fontes oficiais.

## Créditos
Projeto-base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
