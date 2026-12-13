# Sprint 5 — Caderneta Digital do Coordenador de Turno

**Datas:** 10 a 13 de Dezembro de 2026 (semanas simuladas 9 e 10; entrega a 13 de Dezembro)
**Grupo:** G__ · **Turma:** M__
**Membros:** Mauro Martins, Rossana Bastos, Josemar Nzola
**Product Owner:** Rossana Bastos · **Scrum Master:** Josemar Nzola · **Developers:** os três membros
**Etiqueta Git no fim da sprint:** `sprint-5`

> Regra do laboratório: cada evento é registado **no próprio dia**, através de um pedido de integração que actualiza este ficheiro. Escrevam o que realmente aconteceu e não alterem datas.

---

## 1. Planeamento da sprint

**Data do planeamento:** __/12/2026 (escrever a data real; se foi depois de 10/12, registar o atraso na retrospectiva)
**Participantes:** (todos os membros)

### Objectivo da Sprint

> No fim da Sprint 5, o produto está fechado e entregue: o coordenador vê os lembretes dos prazos das medidas e das reuniões ao abrir a aplicação, os testes manuais estão feitos, e o relatório, o README e o repositório estão prontos para a defesa.

### Porque este objectivo

É a última sprint e termina na entrega (13 de Dezembro). Os cinco módulos do produto mínimo e quatro dos pedidos extra já estão feitos. Só cabe mais um pedido pequeno: os **lembretes** (RF20, UC18), mostrados dentro da aplicação, que reaproveitam os prazos das medidas e as reuniões da Sprint 4. A **gestão de utilizadores** (RF18, UC16) **não** entra: nesta fase os perfis vêm dos dados de demonstração e não há tempo para a fazer com a segurança devida. Fica registada como prevista, com esta justificação (Actividade 10).

### Lista da sprint (issues escolhidas)

| N.º | Issue | Ligada a | Responsável | Estado |
|---|---|---|---|---|
| S5-00 | Itens da Sprint 4 que não ficaram concluídos (listar aqui os n.º das issues) | Sprint 4 | quem os tinha | |
| S5-01 | Lembretes na página inicial: medidas com prazo a terminar ou ultrapassado e reuniões dos próximos 3 dias | RF20 (UC18), RN15 | Mauro | |
| S5-02 | Testes automáticos dos lembretes e execução da bateria completa | Lei n.º 22/11 | Rossana | |
| S5-03 | Testes manuais: teclado, telemóvel e contraste em todas as páginas; registar os resultados | RNF01, RNF03, RNF04 | Todos | |
| S5-04 | Corrigir os problemas encontrados nos testes manuais | RNF | quem os encontrou | |
| S5-05 | Relatório final: requisitos, decisões, pedidos aceites e rejeitados, limitações (SQLite), declaração do uso de IA | Actividade 10 | Rossana | |
| S5-06 | README final, `docs/requisitos.md` e diagrama actualizados | Entrega | Josemar | |
| S5-07 | Preparar a defesa: cada membro explica o código que submeteu | Defesa individual | Todos | |
| S5-08 | Fecho: etiqueta `sprint-5`, imagem do quadro, `git log --oneline --graph` | Entrega | Josemar | |

> A gestão de utilizadores (RF18) fica **fora** desta sprint, de propósito: ver «Porque este objectivo».

### Dependências

- S5-01 depende das reuniões (Sprint 4) e dos prazos das medidas (Sprint 3), já integrados.
- S5-04 depende de S5-03.
- S5-05 e S5-06 só fecham depois de S5-01 e S5-04.
- S5-08 é a última tarefa, depois de tudo integrado na `main`.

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

### Dia 1 — 10/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 2 — 11/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 3 — 12/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 4 — 13/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

---

## 3. Revisão da sprint

**Data:** 13/12/2026

- **O que foi demonstrado:** (lembretes na página inicial; percurso completo: ocorrência com vários alunos, medida, encarregado, contacto, reunião e resumo por turma)
- **Demonstração enviada ao coordenador de turno** (link, imagens ou vídeo de 1 a 2 minutos):
- **Retorno recebido:** (se não houver, o Product Owner representa o coordenador e escreve-o aqui; ver as perguntas da secção 9 de `docs/requisitos.md`)
- **Alterações à lista do produto a partir do retorno:**

### Contribuições por membro

| Membro | Contribuição relevante (código, testes ou documentação) | Revisão de código feita a um colega (link do PR) |
|---|---|---|
| Mauro Martins | | (reviu Rossana) |
| Rossana Bastos | | (reviu Josemar) |
| Josemar Nzola | | (reviu Mauro) |

---

## 4. Retrospectiva da sprint

**Data:** 13/12/2026

- **O que correu bem:**
- **O que correu mal:**
- **O que aprendemos para trabalhos futuros** (acções concretas):
- **Itens que ficam por fazer** (RF18 gestão de utilizadores) **e porquê:**
- **Revisão da secção «Desafio a vigiar» do `processo.md`:** (actualizada? sim/não)

> Esta é a última sprint: a retrospectiva final serve também de balanço do projecto para o relatório.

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
git tag sprint-5
git push --tags
```

- [ ] Etiqueta `sprint-5` criada no último commit da sprint
- [ ] Imagem do quadro no fim da sprint guardada para o relatório
- [ ] `git log --oneline --graph` guardado para o relatório
- [ ] Versão a funcionar demonstrada na revisão (e actualizada online, se o grupo publicar)
