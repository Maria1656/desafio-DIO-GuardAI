# GuardAI — Agente de mentoria em cibersegurança

> Projeto inspirado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), com foco em análise defensiva de vulnerabilidades e segurança de aplicações (AppSec).

O GuardAI foi organizado como um agente de mentoria em cibersegurança. A proposta é compreender o contexto, explicar riscos, orientar investigação autorizada e apoiar a validação de correções.

## Objetivos
- Especializar o agente com a skill `vulnerability-analysis`.
- Acrescentar fundamentos de segurança à base de conhecimento.
- Ajustar persona e instruções centrais para análise defensiva.
- Demonstrar SQL Injection em exemplo local e a correção com consulta parametrizada.
- Documentar os cenários registrados durante a atividade.

## Estrutura
```text
AGENTS.md
README.md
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
scripts/
```

Este repositório contém a configuração especializada e os exemplos documentados nesta atividade; não é uma cópia integral do repositório original do DIO Agent.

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
As anotações da atividade estão em [docs/anotacoes-da-atividade.md](docs/anotacoes-da-atividade.md), e as capturas de tela estão em [docs/evidencias/](docs/evidencias/). Os materiais foram copiados para este repositório; não é necessário acessar uma página externa. Este repositório não afirma que testes não executados foram realizados.

## Projeto bônus: rastreabilidade da cafeicultura
A skill `coffee-traceability-mentor` em `.agents/skills/` é um complemento independente da atividade GuardAI. Ela apoia a aprendizagem sobre blockchain e rastreabilidade da cadeia produtiva do café. O documento de pesquisa não define ainda uma rede, linguagem ou arquitetura final; a skill orienta a avaliação de alternativas sem assumir essas decisões.

No Windows, instale a skill global no diretório Gemini indicado executando `scripts/install-coffee-skill.ps1` no PowerShell. A instalação global é local e não é feita pelo commit do GitHub.

## Segurança
Use orientações de análise apenas em sistemas próprios ou com autorização explícita. Não versionar senhas, tokens, chaves privadas ou dados sensíveis. Confirme CVEs e referências MITRE ATT&CK em fontes oficiais.

## Créditos
Projeto-base de referência: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
