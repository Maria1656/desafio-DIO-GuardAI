# Fundamentos de Segurança da Informação

## Conceitos
- **Ativo:** recurso de valor, como dados, aplicações, infraestrutura e serviços.
- **Ameaça:** circunstância ou agente capaz de causar impacto negativo.
- **Vulnerabilidade:** fraqueza que pode ser explorada por uma ameaça.
- **Risco:** combinação contextual de probabilidade e impacto.
- **Exploração:** uso de uma vulnerabilidade para produzir efeito não autorizado.

## Tríade CIA
- **Confidencialidade:** acesso apenas por entidades autorizadas.
- **Integridade:** proteção contra alteração indevida.
- **Disponibilidade:** acesso confiável quando necessário.

## Princípios e controles
Menor privilégio, defesa em profundidade, segurança por padrão, atualização contínua, autenticação forte, logs protegidos, backups testados e validação de entrada.

## Segurança de aplicações
### SQL Injection
Ocorre quando dados controlados pelo usuário alteram indevidamente a estrutura de uma consulta SQL. A mitigação principal é usar consultas parametrizadas (prepared statements), além de limitar privilégios do usuário do banco.

### Gestão de segredos
Nunca versionar senhas, tokens ou chaves. Usar mecanismos de gestão de segredos e rotacionar credenciais expostas.

## Processo de análise
1. Confirmar autorização e escopo.
2. Identificar ativos e tecnologias.
3. Coletar evidências sem alterar o ambiente.
4. Avaliar probabilidade e impacto.
5. Recomendar mitigação.
6. Validar em ambiente controlado.
7. Registrar limitações e risco residual.

## Referências
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
