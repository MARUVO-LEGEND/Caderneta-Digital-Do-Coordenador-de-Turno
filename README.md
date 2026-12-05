# Caderneta Digital do Coordenador de Turno

Aplicação web responsiva (computador e telemóvel) para apoiar o coordenador de turno.
Esta versão corresponde ao **Sprint 3**: ocorrências com vários alunos, testemunhas e intervenientes, e medidas com estado de cumprimento. Inclui a base necessária (autenticação por perfil, turmas e alunos) e a ficha do aluno com histórico.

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
| `caderneta/escola.py` | Painel, turmas, alunos e histórico do aluno |
| `caderneta/auth.py` | Início de sessão e acesso por perfil |
| `caderneta/templates/`, `static/style.css` | Interface responsiva e acessível (S3-03) |
| `caderneta/db.py` | Ligação à BD e dados fictícios (S3-06) |
| `tests/` | Testes automáticos (S3-06) |

### Modelo de dados (resumo)

`utilizador`, `turma`, `aluno`, `ocorrencia`, `ocorrencia_aluno` (liga **vários alunos** a uma ocorrência, como envolvidos ou testemunhas), `ocorrencia_pessoa` (testemunhas e intervenientes que não são alunos) e `medida` (por aluno e ocorrência, com estado `por_cumprir`, `em_cumprimento` ou `cumprida`).

### Segurança

- Palavras-passe guardadas com hash (Werkzeug), nunca em texto simples.
- Acesso por perfil no servidor: a direcção não consegue criar nem alterar, mesmo que escreva o endereço à mão.
- Token CSRF em todos os formulários; consultas SQL parametrizadas; texto escapado nos modelos; cookie de sessão `HttpOnly` e `SameSite=Lax`.
- Redirecionamento após o login só para endereços do próprio site.

### Limitação ao publicar

A base de dados é um ficheiro SQLite. Em plataformas como a Vercel o sistema de ficheiros das funções é só de leitura (e `/tmp` é temporário), por isso os dados **não persistiriam**. Para publicar, use uma base de dados externa e explique a limitação no relatório.

## 2. Manual do utilizador (resumo)

1. **Entrar:** introduza o e-mail e a palavra-passe.
2. **Registar uma ocorrência:** *Ocorrências* → *Registar ocorrência*. Indique data, tipo e descrição, marque os alunos envolvidos (pode escolher vários, de turmas diferentes), os alunos testemunhas e, opcionalmente, outras pessoas, uma por linha no formato «Nome; Função».
3. **Registar uma medida:** abra a ocorrência → *Registar medida*. Só pode escolher alunos envolvidos nessa ocorrência.
4. **Acompanhar o cumprimento:** na ocorrência, altere o estado da medida (por cumprir, em cumprimento, cumprida).
5. **Histórico do aluno:** *Alunos* → nome do aluno. Mostra as ocorrências e as medidas.
6. **Painel inicial:** totais e medidas com prazo ultrapassado.

Acessibilidade: navegação só com teclado, ligação «Saltar para o conteúdo», etiquetas em todos os campos, mensagens de erro que explicam como corrigir (com ligação ao campo), contraste elevado e adaptação ao telemóvel.

## 3. Relatório de testes

```bash
python -m pytest -q
```

Resultado da última execução: **21 testes, todos aprovados**. Cobrem: exigência de início de sessão, mensagem de erro no login, protecção CSRF, perfil de direcção só de consulta, registo de ocorrência com vários alunos, validações (data futura, hora, tipo, descrição, alunos), escape de HTML, edição, pesquisa, registo de medidas, mudança de estado, histórico do aluno, painel e redirecionamento seguro.

Testes manuais ainda por fazer pelo grupo (registar no relatório): navegação só com teclado, ecrã de telemóvel e contraste.
