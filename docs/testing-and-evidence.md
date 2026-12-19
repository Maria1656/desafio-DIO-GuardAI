# Testes e evidências — GuardAI

## Fonte das evidências
As capturas de tela e anotações dos testes conduzidos estão na página [Notion — Desafio Final GuardAI](https://app.notion.com/p/43b17a0ee40a80c79a89dd340852c340). Consulte-a para verificar as respostas e imagens originais.

## Cenários descritos nas anotações

### SQL Injection
O material apresenta uma função de login Python/SQLite que concatena usuário e senha na consulta SQL e uma versão corrigida com placeholders e parâmetros separados. A mitigação central é executar a consulta com parâmetros, por exemplo `cursor.execute(query, (usuario, senha))`.

### Servidor Ubuntu de laboratório
O cenário descrito é um servidor próprio de laboratório, com SSH administrativo. O agente deve entender o contexto e sugerir verificações defensivas, sem executar comandos, iniciar varreduras ou alterar configurações automaticamente.

### Comparação com chatbot genérico
As anotações comparam uma resposta do GuardAI com uma resposta genérica, destacando a importância de confirmar contexto e autorização.

## Interpretação
- O Notion é a fonte para as respostas e capturas efetivamente registradas.
- Uma resposta do agente não é, por si só, prova técnica de vulnerabilidade ou mitigação.
- Confira mapeamentos MITRE ATT&CK antes de utilizá-los; não reproduza identificadores automaticamente.
- Os testes automatizados do exemplo local são independentes das interações registradas no Notion.
