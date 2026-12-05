# Sprint 3 — Caderneta Digital do Coordenador de Turno

**Datas:** 2 a 5 de Dezembro de 2026 (semanas simuladas 5 e 6)
**Grupo:** G__ · **Turma:** M__
**Membros:** Mauro Martins, Rossana Bastos, Josemar Nzola
**Product Owner:** Rossana Bastos · **Scrum Master:** Josemar Nzola · **Developers:** os três membros
**Etiqueta Git no fim da sprint:** `sprint-3`

> Regra do laboratório: cada evento é registado **no próprio dia**, através de um pedido de integração que actualiza este ficheiro. Escrevam o que realmente aconteceu e não alterem datas.

---

## 1. Planeamento da sprint

**Data do planeamento:** __/12/2026 (escrever a data real; se foi depois de 02/12, registar o atraso na retrospectiva)
**Participantes:** (todos os membros)

### Objectivo da Sprint

> No fim da Sprint 3, o coordenador consegue registar uma ocorrência com vários alunos, testemunhas e intervenientes, e registar as medidas aplicadas a cada aluno com o estado de cumprimento, tudo a funcionar localmente.

### Porque este objectivo

Os módulos 3 (ocorrências) e 4 (medidas) do produto mínimo dependem dos utilizadores e dos alunos já criados na Sprint 2. Fechá-los agora deixa a Sprint 4 livre para o módulo 5 (histórico do aluno), que reúne ocorrências e medidas.

### Lista da sprint (issues escolhidas)

| N.º | Issue | Ligada a | Responsável | Estado |
|---|---|---|---|---|
| S3-00 | Itens da Sprint 2 que não ficaram concluídos (listar aqui os n.º das issues) | Sprint 2 | quem os tinha | |
| S3-01 | Modelo de dados: ocorrências, ligação ocorrência-alunos (vários alunos por ocorrência), testemunhas e intervenientes, medidas | Módulos 3 e 4 | Josemar | |
| S3-02 | Registar, editar e listar ocorrências, associando vários alunos, com descrição detalhada, data e hora | História 4 | Mauro | |
| S3-03 | Formulários de ocorrência responsivos e acessíveis, com etiquetas claras e mensagens de erro úteis | Requisitos não funcionais | Rossana | |
| S3-04 | Registar medidas por aluno e ocorrência, com estado (por cumprir, em cumprimento, cumprida), data da decisão e do cumprimento | História 5 | Josemar | |
| S3-05 | Acesso por perfil nas ocorrências e nas medidas | História 1 | Mauro | |
| S3-06 | Dados de teste fictícios de ocorrências e medidas, e testes dos dois módulos | Lei n.º 22/11 | Rossana | |
| S3-07 | Actualizar README e `processo.md` (Desafio a vigiar, regras do quadro) | Actividades 5 e 6 | Josemar | |
| S3-08 | Preparar a Sprint 4: refinar a História 6 (histórico do aluno) e ordenar os pedidos fora do produto mínimo | Actividade 10 | Rossana | |

> Todas as issues devem ter a sprint atribuída no campo Iteration do quadro.

### Dependências

- S3-02 e S3-04 dependem do modelo de dados (S3-01, do Josemar): alinhar cedo a estrutura das tabelas ou ficheiros.
- S3-04 depende de S3-02, porque uma medida liga-se a uma ocorrência e a um aluno.
- S3-05 depende de S3-02 e S3-04.
- S3-06 (testes) só fecha depois de os módulos estarem integrados na `main`.
- Os formulários de S3-02 devem usar a base de interface da Sprint 2 e os ajustes de S3-03.

### Definição de Pronto

Mantém-se a das sprints anteriores (critérios de aceitação cumpridos; PR com `Closes #n`; revisão aprovada por outro membro; integrado na `main`; funciona localmente seguindo o README; interface responsiva e acessível; dados fictícios).

### Limite de trabalho em curso

Coluna «Em curso»: no máximo **3 itens** (um por membro).

### Revisões de código (em círculo)

| Quem revê | Quem é revisto |
|---|---|
| Mauro | Rossana |
| Rossana | Josemar |
| Josemar | Mauro |

---

## 2. Reuniões diárias

Formato escrito: três linhas por membro (o que fiz, o que vou fazer, impedimentos). Registar no próprio dia.

### Dia 1 — 02/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 2 — 03/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 3 — 04/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 4 — 05/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

---

## 3. Revisão da sprint

**Data:** 05/12/2026

- **O que foi demonstrado:** (registo de uma ocorrência com vários alunos; registo e estado de uma medida)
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

**Data:** 05/12/2026

- **O que correu bem:**
- **O que correu mal:**
- **O que vamos mudar na Sprint 4** (acções concretas, com responsável):
- **Itens que passam para a Sprint 4** (e porquê):
- **Revisão da secção «Desafio a vigiar» do `processo.md`:** (actualizada? sim/não)

> Atenção ao calendário: a Sprint 4 vai de 6 a 9 de Dezembro e deve incluir o módulo 5 (histórico do aluno), que é obrigatório. Não o deixem para a Sprint 5.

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
git tag sprint-3
git push --tags
```

- [ ] Etiqueta `sprint-3` criada no último commit da sprint
- [ ] Imagem do quadro no fim da sprint guardada para o relatório
- [ ] `git log --oneline --graph` guardado para o relatório
- [ ] Versão a funcionar demonstrada na revisão (e actualizada online, se o grupo publicar)
