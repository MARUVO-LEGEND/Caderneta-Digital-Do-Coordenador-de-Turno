# Issues e histórias de utilizador (para criar no GitHub)

Copiem cada bloco para uma issue. Etiquetas sugeridas: `processo`, `requisitos`, `tecnico`, `produto-minimo`, `sprint-1`.

---

## Parte A — Issues de processo e arranque (Sprint 1)

**S1-01 · Criar repositório e README** `processo`
Critérios de aceitação:
- Repositório público
- README com nome do projecto, turma, membros e links
- Todos os membros adicionados como colaboradores

**S1-02 · Criar quadro GitHub Projects** `processo`
Critérios de aceitação:
- Quadro ligado ao repositório, com as colunas do fluxo
- Campo Iteration com as 5 sprints e as datas
- Vistas «Lista do produto» e «Sprint actual»
- Quadro público e abre em janela anónima
- Conta `judsonp` convidada com permissão Write

**S1-03 a S1-07 · Secções do `processo.md`** `processo`
Uma issue por secção: Valores do grupo; Equipa; Eventos; Objectivo do Produto e Definição de Pronto; Regras do quadro.
Critérios de aceitação: secção escrita, com fontes indicadas, revista por outro membro.

**S1-08 · Actores e perfis de utilizador** `requisitos`
Critérios de aceitação: lista dos actores e perfis (por exemplo, coordenador de turno, administrador, direcção) com o que cada perfil pode ver e fazer.

**S1-09 · Requisitos funcionais e não funcionais** `requisitos`
Critérios de aceitação: inclui usabilidade (Nielsen), acessibilidade (WCAG 2.2), segurança e responsividade.

**S1-10 · Histórias de utilizador** `requisitos`
Critérios de aceitação: uma issue por história (ver Parte B), cada uma com critérios de aceitação.

**S1-11 · Diagrama de casos de uso** `requisitos`
Critérios de aceitação: actores, casos de uso do produto mínimo e relações; ficheiro guardado no repositório.

**S1-12 · Tecnologias e esqueleto da aplicação** `tecnico`
Critérios de aceitação:
- Decisão registada (linguagem, framework, base de dados ou ficheiros) e justificada no `processo.md`
- Aplicação arranca localmente seguindo o README
- Estrutura de pastas definida

**S1-13 · Ecrã de início de sessão (inicial)** `tecnico` `produto-minimo`
**S1-14 · Rascunho do modelo de dados** `tecnico`
**S1-15 · Protótipo de baixa fidelidade** `requisitos`

---

## Parte B — Histórias de utilizador do produto mínimo

Etiqueta `produto-minimo`. Atribuir ao backlog; entram nas sprints 2 a 4.

**1. Autenticação e perfis**
Como **coordenador de turno**, quero iniciar sessão com palavra-passe, para aceder apenas às funções do meu perfil.
- Palavra-passe guardada com hash, nunca em texto simples
- Credenciais erradas mostram mensagem que explica o que fazer
- Cada perfil só vê o que lhe é permitido
- Sessão pode ser terminada

**2. Gestão de turmas**
Como **coordenador de turno**, quero criar e consultar turnos, cursos, classes e turmas, para organizar os alunos.
- Criar, editar e listar turmas
- Cada turma pertence a turno, curso e classe

**3. Gestão de alunos**
Como **coordenador de turno**, quero registar e consultar alunos associados a uma turma, para os identificar rapidamente.
- Formulário com etiquetas claras e validação com mensagens de erro úteis
- Pesquisa por nome e por turma
- Apenas dados fictícios

**4. Registo de ocorrências**
Como **coordenador de turno**, quero registar uma ocorrência com descrição, data, testemunhas e intervenientes, associando vários alunos, para ter o acontecimento documentado.
- Uma ocorrência pode ter vários alunos associados
- Descrição detalhada, data e hora
- Campo para testemunhas e intervenientes

**5. Registo de medidas**
Como **coordenador de turno**, quero registar a medida aplicada a cada aluno e o seu estado de cumprimento, para acompanhar a sua execução.
- Medida ligada a ocorrência e aluno
- Estados: por cumprir, em cumprimento, cumprida
- Data da decisão e do cumprimento

**6. Histórico do aluno**
Como **coordenador de turno**, quero consultar o histórico individual de um aluno (ocorrências e medidas), para decidir com informação completa.
- Lista cronológica de ocorrências e medidas do aluno
- Acessível a partir da ficha do aluno

---

## Parte C — Pedidos fora do produto mínimo (C1 a C5 desenvolvidos nas Sprints 4 e 5; C6 gestão de utilizadores não desenvolvida, justificada em `requisitos.md`)

Etiqueta `fora-do-minimo`. Ordem: 1) encarregados e contactos; 2) resumo de ocorrências por turma; 3) agendar reuniões; 4) lembretes e notificações (dentro da aplicação); 5) gestão de utilizadores pela interface.

**C1. Registar e associar encarregados** — Como coordenador de turno, quero registar encarregados de educação e associá-los aos alunos, para saber quem contactar. *Critérios:* um encarregado pode ter vários educandos; um aluno pode ter mais de um encarregado.
**C2. Registar contactos com encarregados** — Como coordenador de turno, quero registar cada contacto com um encarregado (data, meio, resumo), para saber se já foi contactado. *Critérios:* o contacto aparece na ficha do aluno.
**C3. Resumo de ocorrências por turma** — Como direcção, quero ver o resumo das ocorrências por turma e por período, para o relatório do fim do trimestre. *Critérios:* contagem por turma e por tipo; filtro por datas.
**C4. Agendar reuniões** — Como coordenador de turno, quero agendar reuniões com data, hora, participantes e motivo, para acompanhar os alunos. *Critérios:* não se agenda no passado; lista de reuniões futuras.
**C5. Lembretes e notificações** — Como coordenador de turno, quero ser avisado antes do prazo das medidas e das reuniões, para não deixar nada por fazer. *Critérios:* os avisos aparecem ao abrir a aplicação.
**C6. Gestão de utilizadores** — Como administrador, quero criar utilizadores e atribuir perfis, para controlar quem acede. *Critérios:* só o administrador acede a este ecrã.
