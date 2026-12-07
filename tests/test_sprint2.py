from conftest import entrar, post, token

TURMA_OK = {"nome": "IG10B", "turno": "Tarde", "curso": "Informática de Gestão", "classe": "10.ª"}


# ---- Autenticação ----------------------------------------------------------
def test_pagina_exige_login(client):
    for url in ("/", "/turmas", "/alunos", "/alunos/1"):
        r = client.get(url)
        assert r.status_code == 302 and "/login" in r.headers["Location"]


def test_login_correcto_e_logout(client):
    assert entrar(client, "coordenador@escola.test", "Coord#2026").status_code == 302
    assert client.get("/").status_code == 200
    post(client, "/logout", {})
    assert client.get("/").status_code == 302


def test_login_errado_mostra_mensagem_util(client):
    for email, pw in (("coordenador@escola.test", "errada"), ("naoexiste@escola.test", "Coord#2026")):
        r = entrar(client, email, pw)
        assert r.status_code == 200
        assert "incorrectos. Verifique os dados" in r.get_data(as_text=True)


def test_palavra_passe_nao_fica_em_texto_simples(app):
    with app.app_context():
        from caderneta.db import get_db
        for r in get_db().execute("SELECT password_hash FROM utilizador").fetchall():
            assert "#2026" not in r["password_hash"]


def test_post_sem_csrf_e_rejeitado(coord):
    assert coord.post("/turmas", data=TURMA_OK).status_code == 400


# ---- Acesso por perfil -----------------------------------------------------
def test_direcao_consulta_mas_nao_altera(direcao):
    assert direcao.get("/turmas").status_code == 200
    assert direcao.get("/alunos").status_code == 200
    for url in ("/alunos/novo", "/turmas/1/editar", "/alunos/1/editar"):
        assert direcao.get(url).status_code == 403
    assert post(direcao, "/turmas", TURMA_OK).status_code == 403
    assert post(direcao, "/alunos/novo", {"numero": "9", "nome": "X", "turma_id": "1"}).status_code == 403
    html = direcao.get("/alunos").get_data(as_text=True)
    assert "Registar aluno" not in html and "Editar" not in html


def test_admin_pode_alterar(client):
    entrar(client, "admin@escola.test", "Admin#2026")
    assert client.get("/alunos/novo").status_code == 200


# ---- Turmas ----------------------------------------------------------------
def test_criar_turma(coord):
    assert post(coord, "/turmas", TURMA_OK).status_code == 302
    assert "IG10B" in coord.get("/turmas").get_data(as_text=True)


def test_validacao_e_duplicado_da_turma(coord):
    html = post(coord, "/turmas", {"nome": "", "turno": "Madrugada", "curso": "", "classe": ""}).get_data(as_text=True)
    assert "Indique o nome da turma" in html and "Escolha o turno" in html
    assert "Indique o curso" in html and "Indique a classe" in html
    post(coord, "/turmas", TURMA_OK)
    assert "Esta turma já existe" in post(coord, "/turmas", TURMA_OK).get_data(as_text=True)


def test_editar_turma(coord):
    assert post(coord, "/turmas/1/editar", dict(TURMA_OK, nome="IG10Z")).status_code == 302
    assert "IG10Z" in coord.get("/turmas").get_data(as_text=True)
    assert coord.get("/turmas/999/editar").status_code == 404


# ---- Alunos ----------------------------------------------------------------
def test_registar_aluno(coord):
    assert post(coord, "/alunos/novo", {"numero": "4001", "nome": "Aluno Novo Fictício", "turma_id": "1"}).status_code == 302
    assert "Aluno Novo Fictício" in coord.get("/alunos").get_data(as_text=True)


def test_validacao_e_duplicado_do_aluno(coord):
    html = post(coord, "/alunos/novo", {"numero": "", "nome": "", "turma_id": "999"}).get_data(as_text=True)
    assert "Indique o número do aluno" in html and "Indique o nome completo" in html and "Escolha a turma" in html
    html = post(coord, "/alunos/novo", {"numero": "1001", "nome": "Duplicado", "turma_id": "1"}).get_data(as_text=True)
    assert "Já existe um aluno com este número" in html


def test_editar_aluno(coord):
    r = post(coord, "/alunos/1/editar", {"numero": "1001", "nome": "Teresa D. Alterada", "turma_id": "2"})
    assert r.status_code == 302
    html = coord.get("/alunos/1").get_data(as_text=True)
    assert "Teresa D. Alterada" in html and "EL11B" in html
    html = post(coord, "/alunos/1/editar", {"numero": "1002", "nome": "X", "turma_id": "1"}).get_data(as_text=True)
    assert "Já existe outro aluno com este número" in html


def test_pesquisa_de_alunos(coord):
    assert "Teresa Domingos" in coord.get("/alunos?q=Teresa").get_data(as_text=True)
    assert "Nenhum aluno encontrado" in coord.get("/alunos?q=naoexiste").get_data(as_text=True)
    html = coord.get("/alunos?turma=2").get_data(as_text=True)
    assert "Joana Mateus" in html and "Teresa Domingos" not in html


def test_texto_e_escapado(coord):
    post(coord, "/alunos/novo", {"numero": "5001", "nome": "<script>alert(1)</script>", "turma_id": "1"})
    html = coord.get("/alunos").get_data(as_text=True)
    assert "<script>alert(1)</script>" not in html and "&lt;script&gt;" in html
