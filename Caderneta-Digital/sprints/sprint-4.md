# Sprint 4 — Caderneta Digital do Coordenador de Turno

**Datas:** 6 a 9 de Dezembro de 2026 (semanas simuladas 7 e 8)
**Grupo:** G__ · **Turma:** M__
**Membros:** Mauro Martins, Rossana Bastos, Josemar Nzola
**Product Owner:** Rossana Bastos · **Scrum Master:** Josemar Nzola · **Developers:** os três membros
**Etiqueta Git no fim da sprint:** `sprint-4`

> Regra do laboratório: cada evento é registado **no próprio dia**, através de um pedido de integração que actualiza este ficheiro. Escrevam o que realmente aconteceu e não alterem datas.

---

## 1. Planeamento da sprint

**Data do planeamento:** __/12/2026 (escrever a data real; se foi depois de 06/12, registar o atraso na retrospectiva)
**Participantes:** (todos os membros)

### Objectivo da Sprint

> No fim da Sprint 4, o coordenador consegue registar encarregados de educação e associá-los aos alunos, registar os contactos com eles, agendar reuniões de acompanhamento e a direcção consegue ver o resumo das ocorrências por turma e por período, tudo a funcionar localmente.

### Porque este objectivo

Os cinco módulos do produto mínimo ficaram prontos até à Sprint 3. Os pedidos do coordenador que sobraram foram ordenados em `docs/requisitos.md` (secção 6). Esta sprint desenvolve os quatro primeiros da ordem: encarregados e contactos (fecham o cenário 2 do enunciado), resumo por turma (fecha o cenário 3) e reuniões (usam os encarregados como participantes). Lembretes (RF20) e gestão de utilizadores (RF18) ficam para a Sprint 5, **se houver tempo**, porque dependem das reuniões e podem ser substituídos pelos dados de demonstração.

### Lista da sprint (issues escolhidas)

| N.º | Issue | Ligada a | Responsável | Estado |
|---|---|---|---|---|
| S4-00 | Itens da Sprint 3 que não ficaram concluídos (listar aqui os n.º das issues) | Sprint 3 | quem os tinha | |
| S4-01 | Modelo de dados: encarregado, ligação aluno-encarregado, contacto, reunião e participantes | RF15, RF16, RF19, RN13, RN14 | Josemar | |
| S4-02 | Registar, editar, listar e consultar encarregados, associando vários educandos | RF15 (UC13) | Mauro | |
| S4-03 | Registar contactos com encarregados e mostrá-los na ficha do aluno e do encarregado | RF16 (UC14) | Mauro | |
| S4-04 | Resumo de ocorrências por turma, com filtro por período e por tipo | RF17 (UC15) | Rossana | |
| S4-05 | Agendar reuniões (data, hora, motivo, participantes) e alterar o estado | RF19 (UC17), RN14 | Josemar | |
| S4-06 | Acesso por perfil nos módulos novos (direcção só consulta) e dados de demonstração | RF02 | Rossana | |
| S4-07 | Testes automáticos dos módulos novos (`tests/test_sprint4.py`) | Lei n.º 22/11 | Rossana | |
| S4-08 | Testes manuais: teclado, telemóvel e contraste nas páginas novas; registar os resultados | RNF | Todos | |
| S4-09 | Actualizar README, `docs/requisitos.md` e preparar a Sprint 5 (lembretes e gestão de utilizadores) | Actividade 10 | Josemar | |

> Todas as issues devem ter a sprint atribuída no campo Iteration do quadro.

### Dependências

- S4-02, S4-03 e S4-05 dependem do modelo de dados (S4-01).
- S4-03 depende de S4-02, porque um contacto liga um aluno a um dos seus encarregados.
- S4-05 depende de S4-02, porque os encarregados são participantes das reuniões.
- S4-04 só usa dados já existentes (ocorrências, alunos e medidas), por isso pode começar logo.
- S4-07 só fecha depois de os módulos estarem integrados na `main`.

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

### Dia 1 — 06/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 2 — 07/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 3 — 08/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

### Dia 4 — 09/12/2026

| Membro | O que fiz | O que vou fazer | Impedimentos |
|---|---|---|---|
| | | | |

---

## 3. Revisão da sprint

**Data:** 09/12/2026

- **O que foi demonstrado:** (registo de um encarregado com dois educandos; registo de um contacto; agendamento de uma reunião; resumo por turma com filtro de datas)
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

**Data:** 09/12/2026

- **O que correu bem:**
- **O que correu mal:**
- **O que vamos mudar na Sprint 5** (acções concretas, com responsável):
- **Itens que passam para a Sprint 5** (e porquê):
- **Revisão da secção «Desafio a vigiar» do `processo.md`:** (actualizada? sim/não)

> Atenção ao calendário: a Sprint 5 vai de 10 a 13 de Dezembro e termina na entrega. Deve servir para lembretes (RF20) e gestão de utilizadores (RF18) **só se houver tempo**, e sobretudo para correcções, relatório final, preparação da defesa e a etiqueta final. Os pedidos que não ficarem feitos ficam registados como previstos, com justificação.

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
git tag sprint-4
git push --tags
```

- [ ] Etiqueta `sprint-4` criada no último commit da sprint
- [ ] Imagem do quadro no fim da sprint guardada para o relatório
- [ ] `git log --oneline --graph` guardado para o relatório
- [ ] Versão a funcionar demonstrada na revisão (e actualizada online, se o grupo publicar)
