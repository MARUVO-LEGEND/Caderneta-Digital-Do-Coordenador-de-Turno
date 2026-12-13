from conftest import entrar, post, token

OCORRENCIA_OK = {
    "data": "2026-12-04", "hora": "09:30", "local": "Sala 12", "tipo": "Falta de respeito",
    "descricao": "O aluno respondeu de forma desrespeitosa ao professor durante a aula.",
    "envolvidos": ["1", "5"], "alunos_testemunhas": ["2"],
    "testemunhas": "Prof. Demo Silva; Professor", "intervenientes": "Funcionário Demo Costa; Funcionário",
}


# ---- Autenticação e perfis ------------------------------------------------
def test_pagina_exige_login(client):
    r = client.get("/ocorrencias")
    assert r.status_code == 302 and "/login" in r.headers["Location"]


def test_login_errado_mostra_mensagem_util(client):
    r = entrar(client, "coordenador@escola.test", "errada")
    assert r.status_code == 200
    assert "incorrectos. Verifique os dados" in r.get_data(as_text=True)


def test_post_sem_csrf_e_rejeitado(coord):
    r = coord.post("/ocorrencias/nova", data=OCORRENCIA_OK)
    assert r.status_code == 400


def test_direcao_consulta_mas_nao_regista(direcao):
    assert direcao.get("/ocorrencias").status_code == 200
    assert direcao.get("/ocorrencias/1").status_code == 200
    assert direcao.get("/ocorrencias/nova").status_code == 403
    assert post(direcao, "/ocorrencias/nova", OCORRENCIA_OK).status_code == 403
    assert post(direcao, "/medidas/1/estado", {"estado": "cumprida"}).status_code == 403
    assert "Registar ocorrência" not in direcao.get("/ocorrencias").get_data(as_text=True)


# ---- Ocorrências -----------------------------------------------------------
def test_registar_ocorrencia_com_varios_alunos(coord, app):
    r = post(coord, "/ocorrencias/nova", OCORRENCIA_OK)
    assert r.status_code == 302
    oc_id = int(r.headers["Location"].rstrip("/").split("/")[-1])
    html = coord.get(f"/ocorrencias/{oc_id}").get_data(as_text=True)
    assert "Teresa Domingos" in html and "Joana Mateus" in html  # dois envolvidos
    assert "Paulo Sebastião" in html  # aluno testemunha
    assert "Prof. Demo Silva" in html and "Funcionário Demo Costa" in html
    with app.app_context():
        from caderneta.db import get_db
        n = get_db().execute(
            "SELECT count(*) FROM ocorrencia_aluno WHERE ocorrencia_id = ? AND papel = 'envolvido'", (oc_id,)
        ).fetchone()[0]
        assert n == 2


def test_validacao_da_ocorrencia(coord):
    r = post(coord, "/ocorrencias/nova", {"data": "2999-01-01", "hora": "25:99", "tipo": "", "descricao": "curta"})
    html = r.get_data(as_text=True)
    assert r.status_code == 200
    assert "não pode ser no futuro" in html
    assert "formato HH:MM" in html
    assert "Escolha o tipo de ocorrência" in html
    assert "mínimo de 10 caracteres" in html
    assert "pelo menos um aluno envolvido" in html


def test_aluno_nao_pode_ser_envolvido_e_testemunha(coord):
    dados = dict(OCORRENCIA_OK, alunos_testemunhas=["1"])
    html = post(coord, "/ocorrencias/nova", dados).get_data(as_text=True)
    assert "envolvido e testemunha ao mesmo tempo" in html


def test_aluno_inexistente_e_rejeitado(coord):
    html = post(coord, "/ocorrencias/nova", dict(OCORRENCIA_OK, envolvidos=["9999"])).get_data(as_text=True)
    assert "não existe" in html


def test_linha_de_pessoa_mal_formatada(coord):
    html = post(coord, "/ocorrencias/nova", dict(OCORRENCIA_OK, testemunhas="; sem nome")).get_data(as_text=True)
    assert "Nome; Função" in html


def test_texto_e_escapado(coord):
    dados = dict(OCORRENCIA_OK, descricao="<script>alert(1)</script> discussão no pátio")
    r = post(coord, "/ocorrencias/nova", dados)
    html = coord.get(r.headers["Location"]).get_data(as_text=True)
    assert "<script>alert(1)</script>" not in html and "&lt;script&gt;" in html


def test_editar_ocorrencia(coord):
    r = post(coord, "/ocorrencias/1/editar", dict(OCORRENCIA_OK, tipo="Agressão", envolvidos=["1", "5", "9"]))
    assert r.status_code == 302
    html = coord.get("/ocorrencias/1").get_data(as_text=True)
    assert "Agressão" in html and "Isabel Cassoma" in html


def test_nao_retira_aluno_com_medida(coord):
    # O aluno 1 tem uma medida na ocorrência 1 (dados de demonstração)
    html = post(coord, "/ocorrencias/1/editar", dict(OCORRENCIA_OK, envolvidos=["5", "9"])).get_data(as_text=True)
    assert "já tem medidas registadas" in html


def test_pesquisa_por_turma_e_nome(coord):
    assert "Indisciplina" in coord.get("/ocorrencias?turma=1").get_data(as_text=True)
    assert "Nenhuma ocorrência" in coord.get("/ocorrencias?q=naoexiste").get_data(as_text=True)
    assert "Indisciplina" in coord.get("/ocorrencias?q=Teresa").get_data(as_text=True)


# ---- Medidas ---------------------------------------------------------------
MEDIDA_OK = {"aluno_id": "5", "tipo": "Reunião com o encarregado", "descricao": "Reunião com o encarregado de educação.",
             "data_decisao": "2026-12-04", "prazo": "2026-12-11", "estado": "por_cumprir"}


def test_registar_medida_e_actualizar_estado(coord, app):
    r = post(coord, "/ocorrencias/1/medidas/nova", MEDIDA_OK)
    assert r.status_code == 302
    with app.app_context():
        from caderneta.db import get_db
        m = get_db().execute("SELECT * FROM medida WHERE aluno_id = 5").fetchone()
        assert m["estado"] == "por_cumprir" and m["data_cumprimento"] is None
        mid = m["id"]
    post(coord, f"/medidas/{mid}/estado", {"estado": "em_cumprimento"})
    post(coord, f"/medidas/{mid}/estado", {"estado": "cumprida"})
    with app.app_context():
        from caderneta.db import get_db
        m = get_db().execute("SELECT * FROM medida WHERE id = ?", (mid,)).fetchone()
        assert m["estado"] == "cumprida" and m["data_cumprimento"] is not None
    assert "Cumprida" in coord.get("/ocorrencias/1").get_data(as_text=True)


def test_medida_so_para_aluno_envolvido(coord):
    html = post(coord, "/ocorrencias/1/medidas/nova", dict(MEDIDA_OK, aluno_id="2")).get_data(as_text=True)
    assert "alunos envolvidos nesta ocorrência" in html  # o aluno 2 é só testemunha


def test_validacao_da_medida(coord):
    dados = dict(MEDIDA_OK, tipo="", descricao="x", data_decisao="2026-12-01", prazo="2026-11-30", estado="inventado")
    html = post(coord, "/ocorrencias/1/medidas/nova", dados).get_data(as_text=True)
    assert "Escolha o tipo de medida" in html
    assert "mínimo de 5 caracteres" in html
    assert "anterior à data da ocorrência" in html
    assert "Escolha o estado" in html


def test_estado_invalido_nao_altera(coord, app):
    post(coord, "/medidas/1/estado", {"estado": "inventado"})
    with app.app_context():
        from caderneta.db import get_db
        assert get_db().execute("SELECT estado FROM medida WHERE id = 1").fetchone()[0] == "em_cumprimento"


# ---- Histórico e base ------------------------------------------------------
def test_historico_do_aluno(coord):
    html = coord.get("/alunos/1").get_data(as_text=True)
    assert "Indisciplina" in html and "Advertência escrita" in html and "Em cumprimento" in html


def test_painel_mostra_indicadores(coord):
    html = coord.get("/").get_data(as_text=True)
    assert "ocorrências registadas" in html and "medidas em cumprimento" in html


def test_criar_turma_e_aluno(coord):
    assert post(coord, "/turmas", {"nome": "IG10B", "turno": "Tarde", "curso": "Informática", "classe": "10.ª"}).status_code == 302
    assert "IG10B" in coord.get("/turmas").get_data(as_text=True)
    html = post(coord, "/alunos/novo", {"numero": "1001", "nome": "Duplicado", "turma_id": "1"}).get_data(as_text=True)
    assert "Já existe um aluno com este número" in html


def test_destino_do_login_e_seguro(client):
    t = token(client)
    r = client.post("/login?next=//evil.com", data={"email": "coordenador@escola.test",
                                                    "password": "Coord#2026", "csrf_token": t})
    assert r.headers["Location"] == "/"
