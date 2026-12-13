# Sprint 2 — Caderneta Digital do Coordenador de Turno

**Datas:** 28 de Novembro a 1 de Dezembro de 2026 (semanas simuladas 3 e 4)
**Grupo:** G__ · **Turma:** M__
**Membros:** Mauro Martins, Rossana Bastos, Josemar Nzola
**Product Owner:** Rossana Bastos · **Scrum Master:** Josemar Nzola · **Developers:** os três membros
**Etiqueta Git no fim da sprint:** `sprint-2`

> Regra do laboratório: cada evento é registado **no próprio dia**, através de um pedido de integração que actualiza este ficheiro. Escrevam o que realmente aconteceu e não alterem datas.

---

## 1. Planeamento da sprint

**Data do planeamento:** __/__/2026 (escrever a data real; se foi depois de 28/11, registar o atraso na retrospectiva)
**Participantes:** (todos os membros)

### Objectivo da Sprint

> No fim da Sprint 2, a aplicação tem autenticação por palavra-passe com acesso por perfil e a gestão de turmas e alunos a funcionar localmente, com os dados guardados, para que o coordenador de turno já possa entrar e registar a sua turma e os seus alunos.

### Porque este objectivo

Os dois primeiros módulos do produto mínimo (autenticação com perfis; turmas e alunos) são a base dos outros três. Ocorrências, medidas e histórico só fazem sentido quando já existem utilizadores e alunos na aplicação.

### Lista da sprint (issues escolhidas)

| N.º | Issue | Ligada a | Responsável | Estado |
|---|---|---|---|---|
| S2-00 | Itens da Sprint 1 que não ficaram concluídos (listar aqui os n.º das issues) | Sprint 1 | quem os tinha | |
| S2-01 | Modelo de dados completo: utilizadores, perfis, turnos, cursos, classes, turmas, alunos | Módulos 1 e 2 | Josemar | |
| S2-02 | Autenticação por palavra-passe (palavra-passe guardada com hash) e terminar sessão | História 1 | Mauro | |
| S2-03 | Acesso por perfil: cada perfil só vê e faz o que lhe é permitido | História 1 | Mauro | |
| S2-04 | Gestão de turnos, cursos, classes e turmas (criar, editar, listar) | História 2 | Josemar | |
| S2-05 | Gestão de alunos: registar, editar, listar e pesquisar por nome e por turma | História 3 | Mauro | |
| S2-06 | Interface base responsiva e acessível: layout, formulários com etiquetas, mensagens de erro úteis, navegação por teclado | Requisitos não funcionais | Rossana | |
| S2-07 | Dados de teste fictícios (utilizadores, turmas, alunos) | Lei n.º 22/11 | Rossana | |
| S2-08 | Testes dos três módulos e secção «Relatório de testes» no README | README | Josemar | |
| S2-09 | Actualizar `processo.md` (Desafio a vigiar e lista de ferramentas) e README | Actividades 2 e 6 | Rossana | |
| S2-10 | Rever e ordenar a lista do produto para as sprints 3 a 5, com justificação da ordem | Actividade 10 | Rossana | |

> Todas as issues devem ter a sprint atribuída no campo Iteration do quadro.

### Dependências

- S2-04 depende do modelo de dados (S2-01, ambas do Josemar); S2-05 também depende de S2-01 e de S2-04 (turmas), por isso o Mauro e o Josemar devem alinhar cedo.
- S2-03 depende de S2-02.
- Os formulários de S2-04 e S2-05 devem usar a base de interface de S2-06 (a Rossana partilha cedo o layout e os componentes).
- S2-08 só fecha depois de os módulos estarem integrados na `main`.

### Definição de Pronto

Mantém-se a da Sprint 1 (critérios de aceitação cumpridos; PR com `Closes #n`; revisão aprovada por outro membro; integrado na `main`; funciona localmente seguindo o README; interface responsiva e acessível; dados fictícios).

### Limite de trabalho em curso

Coluna «Em curso»: no máximo **3 itens** (um por membro), como na Sprint 1.

### Revisões de código (em círculo)

| Quem revê | Quem é revisto |
|---|---|
| Mauro | Rossana |
| Rossana | Josemar |
| Josemar | Mauro |

---

## 2. Reuniões diárias

Formato escrito: três linhas por membro (o que fiz, o que vou fazer, impedimentos). Registar no próprio dia.

### Dia 1 — 28/11/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 2 — 29/11/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 3 — 30/11/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 4 — 01/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

---

## 3. Revisão da sprint

**Data:** 01/12/2026

- **O que foi demonstrado:** (login por perfil, criação de turmas, registo de alunos)
- **Demonstração enviada ao coordenador de turno** (link, imagens ou vídeo de 1 a 2 minutos):
- **Retorno recebido:** (se não houver, o Product Owner representa o coordenador e escreve-o aqui)
- **Alterações à lista do produto a partir do retorno:**

### Contribuições por membro

| Membro | Contribuição relevante (código, testes ou documentação) | Revisão de código feita a um colega (link do PR) |
|---|---|---|
| Mauro Martins | | (reviu Rossana) |
| Rossana Bastos | | (reviu Josemar) |
| Josemar Nzola | | (reviu Mauro) |

---

## 4. Retrospectiva da sprint

**Data:** 01/12/2026

- **O que correu bem:**
- **O que correu mal:**
- **O que vamos mudar na Sprint 3** (acções concretas, com responsável):
- **Revisão da secção «Desafio a vigiar» do `processo.md`:** (actualizada? sim/não)

---

## 5. Medidas de fluxo (Actividade 13)

| Medida | Valor | Como foi calculada |
|---|---|---|
| Trabalho em curso (máximo atingido) | | maior número de issues em «Em curso» ao mesmo tempo |
| Débito (itens concluídos na sprint) | | issues em «Concluída» no fim da sprint |
| Idade do item mais antigo ainda em curso | | dias desde que entrou em «Em curso» |
| Tempo de ciclo — issue 1: #__ | | dias entre «Em curso» e «Concluída» |
| Tempo de ciclo — issue 2: #__ | | |
| Tempo de ciclo — issue 3: #__ | | |

**Interpretação (o que estes números mostram e o que vamos mudar):**

---

## 6. Fecho da sprint

```bash
git checkout main
git pull
git tag sprint-2
git push --tags
```

- [ ] Etiqueta `sprint-2` criada no último commit da sprint
- [ ] Imagem do quadro no fim da sprint guardada para o relatório
- [ ] `git log --oneline --graph` guardado para o relatório
- [ ] Versão a funcionar demonstrada na revisão (e actualizada online, se o grupo publicar)
