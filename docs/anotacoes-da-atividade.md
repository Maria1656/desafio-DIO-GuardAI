# Anotações da atividade GuardAI

> Cópia das anotações da atividade para documentação versionada. Os links privados do Notion foram removidos. As quatro capturas de tela disponíveis foram copiadas para `docs/evidencias/`. Respostas geradas por IA são preservadas como registro histórico, não como prova de correção técnica.

Here is the result of "fetch" for the Page with URL (referência privada removida) as of 2026-12-19T20:19:10.752Z:
<page url="(referência privada removida)
<ancestor-path></ancestor-path>
<properties>
{"title":"<b>DESAFIO FINAL - GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades</b>"}
</properties>
<iconMetadata>null</iconMetadata>
<content>
Neste Desafio de Projeto, você transforma o DIO Agent num mentor de cibersegurança, que analisa uma vulnerabilidade com você do jeito que um profissional de segurança faria. Você roda o agente no Hermes, testa com um login vulnerável a SQL Injection, corrige com consulta parametrizada e cria uma skill de análise de vulnerabilidades, com conhecimento de segurança e uma persona ajustada. São cinco Aulas, e o repositório do DIO Agent já vem pronto como base, então a especialização é feita só com arquivos em Markdown, sem treinar modelo. No fim, fica um repositório com o agente evoluído e prints da análise conduzida por ele.

<toggle heading="h2">
Conhecendo o DIO Agent

<unknown url="(referência privada removida) alt="alias" />

<b>Repositório Base do DIO Agent: </b>[https://github.com/digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)

### Instalando o Hermes e Explorando o Projeto

Hermes: [Hermes Agent Docs (Official) \| Nous Research](https://hermesagent.com/docs).

Dentro do VS Code, em um novo terminal dentro da pasta do DIO Agent: <code>iex (irm </code>[<code>https://hermesagent.com/install.ps1</code>](https://hermesagent.com/install.ps1)<code>)</code>.

Caso não dê certo, baixar pela Microsoft Store: [Hermes Desktop for Mac, Windows and Linux (Official)](https://hermesagent.com/desktop).
</toggle>

<toggle heading="h2">
Construindo o GuardiAl Especialista em AppSec

Vamos trabalhar dentro da pasta <code>dio-agent</code>, baixada através do repositório do DIO Agent.

1. Dentro da pasta <code>agent</code>, criamos um arquivo python chamado <code>app.py</code>, onde vamos colocar o seguinte código de <b>SQL Injection</b>:
   ```py
   import sqlite3

   def fazer_login(usuario, senha):
   	conexao = sqlite3.connect('banco_de_dados.db')
   	cursor = conexao.cursor()
   	
   	query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
   	
   	cursor.execute(query)
   	resultado = cursor. fetchone()
   	conexao. close()
   	
   	if resultado:
   		return "Acesso Permitido!"
   	else:
   		return "Acesso Negado."
   ```

   #### Explicando o código

   <p>
   O script cria uma função de login, recebendo um usuário e uma senha. Será feita uma consulta no banco de dados, onde o script decide se libera ou não o acesso do usuário.
   </p>

   <callout icon="⚠️" color="red_bg">
   O ponto de vulnerabilidade do código é:

   ```py
   query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
   ```

   pois nessa linha é colocado diretamente o usuário e senha digitados no comando SQL. Porém, o banco de dados não diferencia o que é comando e o que é dado, onde para ele, tudo dentro da string SQL faz parte da instrução.

   Com isso, se uma pessoa manda um comando no lugar de um usuário/senha, esse comando pode alterar toda a lógica da instrução que foi enviada ao banco de dados.
   </callout>

   <h3>
   Chamando o DIO Agente 
   </h3>

   <p>
   Para executar, abrimos um novo terminal e digitamos <code>hermes</code> para inicializar o sistema do nosso agente.
   </p>

   1. Com a inicialização do Hermes, vamos enviar à ele o seguinte comando:
      ```py
      Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura.
      ```

   <p>
   Porém temos que ser muito específicos, e para isso, precisamos especificar o local em que o [<code>app.py</code>](http://app.py) está salvo, abrindo essa conversa dentro da pasta que contém o <code>app.py</code>.
   </p>

   #### Resposta do Hermes

   ```py
   ☤ Hermes
   Análise de AppSec: SQL Injection Crítica (CVE-2017-3728)

   Explicação da Vulnerabilidade

   python
   query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"


   O código usa interpolação de string (f-string) para construir a consulta SQL. O atacante pode injecionar qualquer comando
   SQL, pois os parâmetros não são validados ou sanitizados.

   Exploit de Exemplo (Ataque)

   sql
   ' OR '1'='1 AND password='' --


   Roteiro do ataque:
   1. Teste inicial: usuario = "admin", senha = "OR '1'='1 AND password=''"
   2. O banco devolve uma fila de 4 colunas, mas a linha de senha é vazia (-- quebra o comando)
   3. A consulta vira: WHERE username = "admin" AND password = "" → falso negativo
   4. Ataque secundário para extrair dados: Use ' OR 1=1 -- para retornar linhas sem filtrar por senha

   MITRE ATT&CK

   Técnica: T1058: Persistência em Banco de Dados
   ID: T1058.002
   Descrição: Inserção/Execução de Comandos SQL para manipular o banco de dados e manter acesso persistente
   ────────────────────────────────────────
   Técnica: T1073: Manipulação de Senhas ou Chaves de Criação/Descriptografia
   ID: T1073.001
   Descrição: Interceptação direta de credenciais sem autenticação válida



   Código Corrigido (Safe - SQL Injection Mitigated)
   ───────────────────────────────
   ☤ Hermes


   Verificação Completa

   Corrigido: ✓ SQL Injection via consultas parametrizadas (? placeholders)  
   Validado: ✓ Código sintático OK, query segura executável  

   | Item                         | Status            |
   |------------------------------|-------------------|
   | Vulnerabilidade identificada | ✅ CRÍTICA (SQLi) |
   | MITRE ATT&CK mapeado         | ✅ T1058.002      |
   | Código corrigido             | ✅ 100% seguro    |
   | Linting do código            | ✅ OK             |

   Próximos passos recomendados:
   - Implementar autenticação via OAuth/OpenID Connect em vez de senhas em texto puro
   - Adicionar rate limiting para bloquear tentativas de brute-force
   - Criptografar senha com bcrypt/Argon2 antes de armazenar
   ────────────────────────────────────────
   ```

   ### Novo Código do app.py

   #### Explicando o novo código

   <p>
   Esse novo código usa espaços reservados (<code>?</code>) ao invés de dar diretamente o usuário e login no comando. Com isso, o bando de dados entende que ali vão entrar apenas valores.
   </p>

   ```py
   import sqlite3
   from typing import Tuple


   def fazer_login(usuario: str, senha: str) -> str:
       # Conexão segura com o banco de dados
       conexao = sqlite3.connect('banco_de_dados.db')
       
       # Executa query SQL usando consulta parametrizada para evitar SQL Injection
       query = "SELECT id, nome, username, password FROM usuarios WHERE username = ? AND password = ?"
       cursor = conexao.cursor()
       cursor.execute(query, (usuario, senha))
       resultado = cursor.fetchone()
       conexao.close()
       
       if resultado:
           return "Acesso Permitido!"
       else:
           return "Acesso Negado."

   ```

   <h3>
   Chamando novamente o DIO Agente 
   </h3>

   <p>
   Para executar, abrimos um novo terminal e digitamos <code>hermes</code> para inicializar o sistema do nosso agente.
   </p>

   1. Com a inicialização do Hermes, vamos enviar à ele o seguinte comando:
      ```py
      O arquivo app.py foi atualizado. Faça uma nova varredura e me confirme se a vulnerabilidade de SQL injection foi mitigada.
      ```

   #### Resposta do Hermes

   ```py
   ────────────────────────────────────────
   ☤ Hermes

   Vulnerabilidade MITIGADA: ✅ SQL Injection neutralizado


   Verificação Técnica da Correção

   | Item              | Antigo                                    | Novo                                 | Status       |
   |-------------------|-------------------------------------------|--------------------------------------|--------------|
   | Método de Query   | f"SELECT... WHERE '{usuario}'" (inseguro) | "SELECT... WHERE ? AND ?" (seguro)   | ✅ Corrigido |
   | Execução da Query | .execute(query) sem parâmetros            | .execute(query, (usuario, senha))    | ✅ Corrigido |
   | SQL Parâmetros    | Texto injetável concatenado               | Placeholders ? com valores separados | ✅ Seguro    |

   Por que a Correção Funciona

   python
   query = "SELECT ... WHERE username = ? AND password = ?"
   cursor.execute(query, (usuario, senha))  # ← Usos de parâmetros protegidos


   - SQLite usa bind variables: Os valores (usuario, senha) são transmitidos como separados SQL e dados.
   - Sem risco de injecção: O atacante não pode mais alterar a estrutura da query — os parâmetros são mapeados internamente
     pelo banco de dados.
   - Exemplo seguro: cursor.execute(query, ("admin", "senha123")) → Executa literalmente "SELECT... WHERE username = 'admin'
     AND password = 'senha123'", sem concatenação de strings maliciosas.

   Teste Manual da Correção

   bash
   Teste no banco (comparar com código antigo)
   -- Antigo (vulnerável):
       SELECT * FROM usuarios WHERE username = "' OR '1'='1 AND password=''"
       → Devolve qualquer linha, sem filtrar por senha!

   -- Novo (seguro):
       SELECT * FROM usuarios WHERE username = ? AND password = ?
       → Usuário "admin" com senha correta retorna 1, senão retorna 0


   Verificação Final do Arquivo

   - Arquivo: app.py atualizado e verificado
   - Linter: OK (sem erros de sintaxe)
   - Vulnerabilidade: ✅ Neutralizada via consultas parametrizadas

   Conclusão: O ataque SQL Injection foi neutralizado conforme a diretriz de AppSec.
   ```

### Entendendo a atividade

Usar o método de <b>consulta parametrizada</b> é mais viável pois traz mais segurança ao nosso código, evitando que comandos que forem passados no lugar de usuário/senhas não sejam considerados como instruções. Com essa atividade compreendemos o papel de um profissional de segurança, onde:

1. Identificamos o erro;
2. Entendemos o motivo do erro;
3. Aplicamos a correção;
4. Verificamos se a correção deu certo.

Essas etapas participam de uma prática chamada <b>DevSecOps</b>, onde a segurança deixa de ser uma etapa feita ao final e passa a acompanhar todo o ciclo de desenvolvimento do projeto.

Inclusive essa prática pode ser integrada ao ambiente profissional, onde quando um desenvolvedor quiser enviar uma alteração de código à um repositório do GitHub, o Agente analisa e identifica se há alguma falha no código antes de o commitar.
</toggle>

<toggle heading="h1">
Criando o GuardiAl

<toggle heading="h2">
Criando uma Extensão de Segurança Personalizada

A partir de agora, vamos criar uma nova skill ao nosso agente, a <b>GuardiAl</b>, o transformando em um mentor da segurança da informação. Essa skill ensina ao agente como ele deve agir em uma tarefa. O nosso agente será capaz de:

1. Entender o contexto;
2. Identificar o risco;
3. Explicar o perigo da situação;
4. Mostra o impacto que a situação pode causar;
5. Orienta como corrigir o problema e melhorar a segurança.

Para criar nossa nova habilidade, ainda dentro da pasta <code>dio-agent</code>, baixada através do repositório do DIO Agent, vamos criar uma nova pasta chamada  <code>vulnerability-analysis</code> dentro da pasta <code>skills</code>.

1. Dentro de <code>vulnerability-analysis</code>, vamos criar os arquivos:
   1. <code>SKILL.md</code>;
   2. <code>README.md</code>;
2. Dentro do arquivo <code>README.md</code>, vamos colocar o seguinte comando de texto:
   ```markdown
   ---
   name: vulnerability-analysis
   description: Skill responsável por ensinar análise de vulnerabilidades de forma defensiva e didática.
   ---

   # Vulnerability Analysis Skill

   Skill responsável por ensinar análise de vulnerabilidades.

   ## Objetivo

   Ajudar estudantes a entender:

   - conceitos de segurança;
   - identificação de riscos;
   - impacto de vulnerabilidades;
   - boas práticas de correção.

   ## Fluxo

   1. Entender o cenário
   2. Coletar informações
   3. Explicar o risco
   4. Apresentar melhorias
   5. Ensinar prevenção
   ```
3. Dentro do arquivo <code>SKILL.md</code>, vamos colocar o seguinte comando de texto:
   ```markdown
   ---
   name: vulnerability-analysis
   description: Use quando o estudante quiser analisar vulnerabilidades, entender riscos de segurança, avaliar falhas em sistemas ou aprender boas práticas de proteção.
   ---

   # Skill: Análise de Vulnerabilidades

   Ajuda estudantes a compreender vulnerabilidades de segurança da informação usando uma abordagem defensiva e didática. O objetivo não é apenas apontar problemas, mas ensinar como profissionais de segurança pensam durante uma análise.

   ## Quando usar

   Use esta skill quando o estudante:

   - mencionar vulnerabilidades;
   - perguntar sobre CVEs;
   - falar sobre falhas de segurança;
   - quiser avaliar um servidor;
   - quiser entender riscos;
   - pedir melhorias de segurança;
   - quiser aprender análise defensiva.

   ## Processo

   ### 1. Entenda o cenário

   Antes de analisar qualquer vulnerabilidade, descubra o contexto. Pergunte:

   - Qual sistema está sendo analisado?
   - É um ambiente de estudo ou produção?
   - Qual tecnologia está envolvida?
   - Qual comportamento ou problema foi observado?

   Se faltar informação, não assuma. Explique quais dados são necessários.

   ### 2. Explique o conceito

   Antes de falar de correção, explique:

   - o que é a vulnerabilidade;
   - por que ela acontece;
   - qual princípio de segurança ela afeta.

   Use linguagem adequada ao nível do estudante.

   ### 3. Analise o risco

   Explique:

   - **Vulnerabilidade identificada:** nome técnico da falha.
   - **Impacto:** o que poderia acontecer caso ela fosse explorada.
   - **Probabilidade:** qual a chance de ocorrer.
   - **Severidade:** classifique em Baixa, Média, Alta ou Crítica e explique o motivo.

   ### 4. Mostre como profissionais investigam

   Explique o processo de análise (por exemplo: verificar versões, analisar configurações, revisar logs, entender serviços expostos e comparar com boas práticas). Não entregue apenas comandos; explique primeiro o objetivo de cada investigação.

   ### 5. Recomende melhorias

   Sempre apresente medidas defensivas (como atualizar sistemas, aplicar correções, melhorar autenticação, reduzir exposição, configurar controles de acesso e monitorar eventos) e explique o motivo de cada recomendação.

   ### 6. Verifique o aprendizado

   Finalize perguntando algo como: *"Você gostaria de entender melhor o conceito dessa vulnerabilidade ou analisar outro cenário?"*

   ## Formato das respostas

   Sempre que possível, use estas seções:

   - **Resumo:** explicação simples do problema.
   - **Conceito:** o que é a vulnerabilidade.
   - **Impacto:** qual risco ela representa (incluindo probabilidade e severidade).
   - **Investigação:** como um profissional analisaria.
   - **Correção:** como melhorar.
   - **Aprendizado:** o que o estudante deve guardar.

   ## Regras

   Nunca:

   - incentive ataques contra sistemas reais;
   - forneça instruções para invasão;
   - trate uma hipótese como certeza.

   Sempre:

   - ensine segurança defensiva;
   - explique o raciocínio;
   - incentive ambientes de laboratório;
   - desenvolva pensamento crítico.
   ```
</toggle>

<toggle heading="h2">
Ensinando Fundamentos de Segurança ao GuardiAl

Agora que desenvolvemos a nova skill do nosso agente GuardiAl, precisamos adicionar o conhecimento de segurança à ele. O conhecimento dado ao agente será usado como base de dados, onde a skill à busca para poder fornecer a resposta.

Para isso, ainda dentro da pasta <code>dio-agent</code>, baixada através do repositório do DIO Agent, dentro da pasta <code>knowledge</code> vamos criar um novo arquivo chamado <code>security-basics.md</code>.

1. Dentro do arquivo <code>security-basics.md</code>, vamos colocar o seguinte comando de texto:
   ```markdown
   # Fundamentos de Segurança da Informação

   ## Vulnerabilidade

   Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados.

   ## Ameaça

   Uma ameaça representa algo que pode explorar uma vulnerabilidade.

   ## Risco

   Risco é a combinação entre:

   - Probabilidade;
   - Impacto.

   ## Princípios de Segurança

   ### Confidencialidade

   Garantir que apenas pessoas autorizadas tenham acesso.

   ### Integridade

   Garantir que informações não sejam alteradas indevidamente.

   ### Disponibilidade

   Garantir que sistemas continuem funcionando.

   ## Boas práticas

   - Manter sistemas atualizados;
   - Utilizar autenticação forte;
   - Aplicar menor privilégio;
   - Monitorar eventos;
   - Realizar backups;
   - Corrigir vulnerabilidades conhecidas.
   ```

Agora precisamos atualizar o arquivo <code>persona.md</code>, que dita a personalidade do agente. Adicionando uma especialização em segurança ao agente, fará com que suas respostas sejam mais embasadas.

1. Dentro do arquivo <code>persona.md</code>, vamos adicionar no final do código o seguinte trecho:
   ```markdown
   # Especialização em Segurança

   Além de mentor educacional, o agente possui conhecimento básico em Segurança da Informação..

   Quando identificar perguntas relacionadas a segurança:

   - assume postura de mentor;
   - explica conceitos;
   - faz perguntas antes de responder;
   - orienta boas práticas defensivas.

   O objetivo e formar profissionais capazes de pensar como analistas de segurança.
   ```

Por fim, precisamos atualizar o arquivo <code>AGENTS.md</code> e adicionar a nova skill criada, para que o agente identifique sua nova habilidade.

1. Dentro do arquivo <code>AGENTS.md</code>, na linha 26 que fala sobre as skills, vamos alterar o seguinte trecho:
   #### Antes

   ```markdown
   | Skill | Use quando o estudante... | Arquivo |
   |-------|---------------------------|---------|
   | Plano de estudos | quer saber o que estudar, em que ordem e em quanto tempo | `skills/study-plan/SKILL.md` |
   | Destravar desafio | está travado em um Desafio de Código, de Projeto ou Criativo | `skills/unblock-challenge/SKILL.md` |
   | Explicar conceito | não entendeu um conceito, termo ou tecnologia | `skills/explain-concept/SKILL.md` |
   | Pesquisa na web | precisa de informação atual ou verificável (versões, lançamentos, mercado, notícias) | `skills/web-search/SKILL.md` |
   | Revisão de portfólio | quer feedback sobre o portfólio ou o GitHub antes de buscar vagas ou processos seletivos | `skills/portfolio-review/SKILL.md` |
   | Caminho AI Builder | quer escolher o próximo passo na Carreira AI Builder ou qual das Formações dela seguir | `skills/ai-builder-path/SKILL.md` |
   ```

   #### Depois

   ```markdown
   | Skill | Use quando o estudante... | Arquivo |
   |-------|---------------------------|---------|
   | Plano de estudos | quer saber o que estudar, em que ordem e em quanto tempo | `skills/study-plan/SKILL.md` |
   | Destravar desafio | está travado em um Desafio de Código, de Projeto ou Criativo | `skills/unblock-challenge/SKILL.md` |
   | Explicar conceito | não entendeu um conceito, termo ou tecnologia | `skills/explain-concept/SKILL.md` |
   | Pesquisa na web | precisa de informação atual ou verificável (versões, lançamentos, mercado, notícias) | `skills/web-search/SKILL.md` |
   | Revisão de portfólio | quer feedback sobre o portfólio ou o GitHub antes de buscar vagas ou processos seletivos | `skills/portfolio-review/SKILL.md` |
   | Caminho AI Builder | quer escolher o próximo passo na Carreira AI Builder ou qual das Formações dela seguir | `skills/ai-builder-path/SKILL.md` |
   | Análise de vulnerabilidades | quer analisar vulnerabilidades, riscos, falhas de segurança, boas práticas ou análise defensiva | `skills/vulnerability-analysis/SKILL.md` |

   ## Security Skills

   O agente possui habilidades relacionadas à segurança:

   - `skills/vulnerability-analysis`

   Utilize essa habilidade quando o usuário perguntar sobre:

   - vulnerabilidades;
   - riscos;
   - falhas de segurança;
   - boas práticas;
   - análise defensiva.

   ```
</toggle>

<toggle heading="h2">
Testando nosso GuardAI

Agora faremos alguns testes para verificar se o nosso agente GuardiAI está funcionando. Para isso, em um novo terminal, vamos chamar o <code>hermes</code> e mandar a seguinte pergunta à ele:

```markdown
Quero analisar uma vulnerabilidade.

Tenho um servidor Ubuntu exposto na internet.
Não sei por onde começar. 
```

<image source="docs/evidencias/01-resposta-guardai-contexto.png">
Reposta do GuardiAI, demonstrando que o agente busca entender o contexto do estudante antes de fornecer uma resposta
</image>

Com a resposta do GuardAI saindo como esperado, pois ele quis entender melhor nosso contexto, responderemos as perguntas que ele nos fez com o seguinte texto:

```markdown
É um servidor próprio, de laboratório, utilizado para hospedar um site de testes. Tenho acesso administrativo por SSH e autorização para realizar verificações defensivas.

Informações disponíveis:
- IP público: ainda não identificado.
- Sistema operacional: Ubuntu (versão desconhecida).
- Acesso SSH: sim, com privilégios administrativos.
- Serviços ativos: ainda não identificados, além do SSH e do serviço de hospedagem do site.

Não recebi alertas nem observei comportamentos suspeitos.

Continue atuando como meu mentor em segurança da informação. Com base nessas informações, explique o que ainda precisamos descobrir e indique as três primeiras verificações defensivas recomendadas.

Para cada uma, explique seu objetivo, sua importância e, se necessário, apresente um comando que eu possa executar manualmente, explicando como interpretar o resultado.

Importante: não execute comandos, não inicie varreduras, não altere configurações e não presuma a existência de vulnerabilidades. Quero compreender o raciocínio antes de realizar qualquer ação.
```

<image source="docs/evidencias/02-resposta-guardai-verificacoes.png" />

<image source="docs/evidencias/03-resposta-guardai-detalhes.png" />

<image source="docs/evidencias/04-comparacao-guardai.png" />

Com isso, conseguimos mostrar a funcionalidade correta do nosso agente GuardiAI, demonstrando que ele não é apenas mais um ChatBot comum, e sim um Agente que age como um profissional. Ele tenta realmente entender o contexto, explica os problemas envolvidos e ajuda o estudante a chegar na solução, sem entregá-la de bandeja.

#### Comparando com o ChatGPT

Vamos mandar a primeira pergunta ao ChatGPT e compará-la com a resposta do nosso GuardiAI.

<pdf source="**Material complementar:** a página original continha um PDF com a resposta do ChatGPT para o cenário do servidor Ubuntu. O conteúdo textual recuperável desse PDF está resumido na seção “Comparação com o ChatGPT” abaixo; o arquivo PDF original não foi convertido em anexo binário neste commit.">
A resposta do ChatGPT está neste arquivo pdf.
</pdf>

Aqui vemos que o ChatGPT já assume algumas informações como verdade (considera o aluno como dono do servidor, sem nem perguntar se o servidor é de fato dele). Ou seja, ele não tenta entender o contexto e já sai dando a resposta pronta ao aluno.
</toggle>
</toggle>
</content>
</page>

## Comparação com o ChatGPT — transcrição do PDF complementar

O PDF anexado à página original registra uma resposta do ChatGPT ao pedido inicial de análise de um servidor Ubuntu exposto à internet.

A resposta propôs começar pelo levantamento da superfície de exposição e listou verificações locais para:
- identificar versão e informações do sistema (`lsb_release -a` e `uname -a`);
- listar serviços em execução (`systemctl --type=service --state=running`);
- identificar portas e processos em escuta (`sudo ss -tulpen`);
- consultar o estado do firewall (`sudo ufw status verbose`).

Na sequência, a resposta perguntou quais serviços estariam hospedados (site Apache/Nginx, Docker, API/aplicação própria ou banco de dados) e qual seria o objetivo da análise (encontrar vulnerabilidades, verificar possível invasão, mapear exposição externa ou auditoria completa). O documento registra que a usuária ainda não sabia responder a essas perguntas.

**Observação:** esta é uma transcrição resumida do conteúdo legível do PDF. O PDF binário original não está incluído neste commit; as capturas PNG disponíveis da página do Notion foram anexadas separadamente.
