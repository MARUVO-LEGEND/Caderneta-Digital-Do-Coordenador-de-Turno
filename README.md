# Caderneta Digital do Coordenador de Turno

Engenharia de Software I · Lab #02 · ISPTEC 2026/2027 · Docente: Judson Paiva

## Equipa

| Membro | Responsabilidade (Scrum) |
|---|---|
| Rossana Bastos | Product Owner |
| Josemar Nzola | Scrum Master |
| Mauro Martins | Developer |

Os três membros também desenvolvem. **Grupo:** G__ · **Turma:** M__

## Onde está cada coisa

| O quê | Onde |
|---|---|
| Requisitos, actores, regras de negócio e casos de uso | [`docs/requisitos.md`](docs/requisitos.md) e [`docs/diagrama-casos-de-uso.png`](docs/diagrama-casos-de-uso.png) |
| Histórias de utilizador e issues | [`docs/issues-e-historias-de-utilizador.md`](docs/issues-e-historias-de-utilizador.md) |
| Registo das sprints (planeamento, reuniões, revisão, retrospectiva, medidas de fluxo) | [`sprints/`](sprints/) |
| Quadro Kanban | (colar aqui o link do GitHub Projects) |
| Processo do grupo (`processo.md`) | (colar aqui o link, se estiver no repositório) |

---

Aplicação web responsiva (computador e telemóvel) para apoiar o coordenador de turno.
Esta versão inclui a **Sprint 2** (autenticação por perfil; criar, editar, listar e pesquisar turmas e alunos) a **Sprint 3** (ocorrências com vários alunos, testemunhas e intervenientes; medidas com estado de cumprimento, mais a ficha do aluno com histórico) a **Sprint 4** (encarregados de educação, contactos, reuniões e resumo de ocorrências por turma) e a **Sprint 5** (lembretes na página inicial). A gestão de utilizadores pela interface (RF18) não foi desenvolvida: os perfis vêm dos dados de demonstração.

> Todos os dados são **fictícios** (Lei n.º 22/11, de 17 de Junho).

## 1. Documentação técnica

**Tecnologias:** Python 3.10+, Flask, SQLite (biblioteca padrão), HTML e CSS, sem JavaScript.

### Instalar e executar localmente

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate        Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt

flask --app caderneta init-db      # cria as tabelas (apaga dados existentes)
flask --app caderneta seed-db      # dados fictícios de demonstração
flask --app caderneta run          # http://127.0.0.1:5000
```

Em produção ou publicação, defina a variável de ambiente `SECRET_KEY` com um valor longo e secreto.

### Contas de demonstração (fictícias)

| Perfil | E-mail | Palavra-passe | Pode |
|---|---|---|---|
| Coordenador | coordenador@escola.test | Coord#2026 | consultar, criar e alterar |
| Administrador | admin@escola.test | Admin#2026 | consultar, criar e alterar |
| Direcção | direcao@escola.test | Direc#2026 | apenas consultar |

### Estrutura

| Ficheiro | Conteúdo |
|---|---|
| `caderneta/schema.sql` | Modelo de dados (issue S3-01) |
| `caderneta/ocorrencias.py` | Ocorrências (S3-02, S3-05) |
| `caderneta/medidas.py` | Medidas e estado de cumprimento (S3-04) |
| `caderneta/encarregados.py` | Encarregados e contactos (S4-02, S4-03) |
| `caderneta/reunioes.py` | Agendamento de reuniões (S4-05) |
| `caderneta/resumo.py` | Resumo de ocorrências por turma (S4-04) |
| `caderneta/escola.py` | Painel, turmas e alunos (criar, editar, pesquisar) e histórico do aluno (S2-04, S2-05) |
| `caderneta/auth.py` | Início de sessão e acesso por perfil |
| `caderneta/templates/`, `static/style.css` | Interface responsiva e acessível (S3-03) |
| `caderneta/db.py` | Ligação à BD e dados fictícios (S3-06) |
| `tests/` | Testes automáticos (S3-06) |

### Modelo de dados (resumo)

`utilizador`, `turma`, `aluno`, `ocorrencia`, `ocorrencia_aluno` (liga **vários alunos** a uma ocorrência, como envolvidos ou testemunhas), `ocorrencia_pessoa` (testemunhas e intervenientes que não são alunos) `medida` (por aluno e ocorrência, com estado `por_cumprir`, `em_cumprimento` ou `cumprida`), `encarregado` e `aluno_encarregado` (um encarregado pode ter vários educandos e um aluno vários encarregados), `contacto` (contactos com encarregados) e `reuniao` com `reuniao_encarregado` e `reuniao_aluno` (participantes).

### Segurança

- Palavras-passe guardadas com hash (Werkzeug), nunca em texto simples.
- Acesso por perfil no servidor: a direcção não consegue criar nem alterar, mesmo que escreva o endereço à mão.
- Token CSRF em todos os formulários; consultas SQL parametrizadas; texto escapado nos modelos; cookie de sessão `HttpOnly` e `SameSite=Lax`.
- Redirecionamento após o login só para endereços do próprio site.

### Limitação ao publicar

A base de dados é um ficheiro SQLite. Em plataformas como a Vercel o sistema de ficheiros das funções é só de leitura (e `/tmp` é temporário), por isso os dados **não persistiriam**. Para publicar, use uma base de dados externa e explique a limitação no relatório.

## 2. Manual do utilizador (resumo)

1. **Entrar:** introduza o e-mail e a palavra-passe.
1b. **Turmas e alunos:** em *Turmas* e *Alunos* o coordenador cria, edita (ligação «Editar») e pesquisa; a direcção só consulta.
2. **Registar uma ocorrência:** *Ocorrências* → *Registar ocorrência*. Indique data, tipo e descrição, marque os alunos envolvidos (pode escolher vários, de turmas diferentes), os alunos testemunhas e, opcionalmente, outras pessoas, uma por linha no formato «Nome; Função».
3. **Registar uma medida:** abra a ocorrência → *Registar medida*. Só pode escolher alunos envolvidos nessa ocorrência.
4. **Acompanhar o cumprimento:** na ocorrência, altere o estado da medida (por cumprir, em cumprimento, cumprida).
5. **Histórico do aluno:** *Alunos* → nome do aluno. Mostra as ocorrências e as medidas.
6. **Encarregados:** *Encarregados* → *Registar encarregado*; escolha os educandos (um ou mais). Para registar um contacto, abra o aluno → *Registar contacto*.
7. **Reuniões:** *Reuniões* → *Agendar reunião*; indique data (não pode ser passada), hora, motivo e participantes. Na reunião pode marcar «Realizada» ou «Cancelada».
8. **Resumo por turma:** *Resumo por turma*; filtre por período. Mostra ocorrências e medidas por turma e por tipo (a direcção também o consulta).
9. **Lembretes e painel inicial:** ao entrar, a página inicial mostra os lembretes (medidas com prazo a terminar nos próximos 3 dias ou já ultrapassado, e reuniões dos próximos 3 dias), os totais e as ocorrências recentes.

Acessibilidade: navegação só com teclado, ligação «Saltar para o conteúdo», etiquetas em todos os campos, mensagens de erro que explicam como corrigir (com ligação ao campo), contraste elevado e adaptação ao telemóvel.

## 3. Relatório de testes

```bash
python -m pytest -q
```

Resultado da última execução: **56 testes, todos aprovados**. Cobrem (`tests/test_sprint2.py`, `test_sprint3.py` e `test_sprint4.py`): encarregados com vários educandos, contactos (data futura, encarregado de outro aluno), reuniões (data passada, hora inválida, sem participantes), resumo por turma e filtro de período, direcção só de consulta nos módulos novos, e ainda exigência de início de sessão, mensagem de erro no login, protecção CSRF, perfil de direcção só de consulta, registo de ocorrência com vários alunos, validações (data futura, hora, tipo, descrição, alunos), escape de HTML, edição, pesquisa, registo de medidas, mudança de estado, histórico do aluno, painel e redirecionamento seguro.

Testes manuais ainda por fazer pelo grupo (registar no relatório): navegação só com teclado, ecrã de telemóvel e contraste.
