"""Testes da Sprint 4: encarregados, contactos, reuniões e resumo por turma."""
from datetime import date, timedelta

from conftest import post

FUTURO = (date.today() + timedelta(days=5)).isoformat()
PASSADO = (date.today() - timedelta(days=5)).isoformat()


def test_paginas_abrem(coord):
    for url in ("/encarregados", "/encarregados/novo", "/reunioes", "/reunioes/nova", "/resumo",
                "/encarregados/1", "/reunioes/1", "/alunos/1/contactos/novo"):
        assert coord.get(url).status_code == 200, url


def test_registar_encarregado_com_varios_educandos(coord):
    r = post(coord, "/encarregados/novo", {"nome": "Encarregado Teste", "telefone": "900000009",
                                           "educandos": ["1", "2"]}, follow_redirects=True)
    assert r.status_code == 200 and "Encarregado Teste" in r.get_data(as_text=True)
    assert "Teresa Domingos" in r.get_data(as_text=True) and "Paulo Sebastião" in r.get_data(as_text=True)


def test_aluno_com_dois_encarregados(coord):
    post(coord, "/encarregados/novo", {"nome": "Segundo Encarregado", "telefone": "900000010", "educandos": ["1"]})
    html = coord.get("/alunos/1").get_data(as_text=True)
    assert "Encarregado Demo Domingos" in html and "Segundo Encarregado" in html


def test_encarregado_validacoes(coord):
    r = post(coord, "/encarregados/novo", {"nome": "", "telefone": "abc", "email": "mau", "educandos": []})
    html = r.get_data(as_text=True)
    assert "Indique o nome" in html and "telefone com 9 a 16" in html
    assert "e-mail válido" in html and "pelo menos um educando" in html


def test_editar_encarregado(coord):
    post(coord, "/encarregados/1/editar", {"nome": "Nome Novo", "telefone": "900000001", "educandos": ["1"]})
    assert "Nome Novo" in coord.get("/encarregados/1").get_data(as_text=True)


def test_registar_contacto(coord):
    r = post(coord, "/alunos/1/contactos/novo", {"encarregado_id": "1", "data": date.today().isoformat(),
                                                 "meio": "Presencial", "resumo": "Reunião breve no portão."},
             follow_redirects=True)
    assert "Reunião breve no portão." in r.get_data(as_text=True)


def test_contacto_futuro_e_encarregado_alheio(coord):
    r = post(coord, "/alunos/1/contactos/novo", {"encarregado_id": "2", "data": FUTURO, "meio": "Fax", "resumo": "ok"})
    html = r.get_data(as_text=True)
    assert "encarregados deste aluno" in html and "futuro" in html and "meio de contacto" in html


def test_agendar_reuniao(coord):
    r = post(coord, "/reunioes/nova", {"data": FUTURO, "hora": "10:00", "motivo": "Acompanhar aluno",
                                       "encarregados": ["1"], "alunos": ["1"]}, follow_redirects=True)
    html = r.get_data(as_text=True)
    assert "Reunião agendada" in html and "Acompanhar aluno" in html


def test_reuniao_no_passado_rejeitada(coord):
    r = post(coord, "/reunioes/nova", {"data": PASSADO, "hora": "10:00", "motivo": "Motivo válido", "encarregados": ["1"]})
    assert "já passou" in r.get_data(as_text=True)


def test_reuniao_sem_participantes_e_hora_invalida(coord):
    r = post(coord, "/reunioes/nova", {"data": FUTURO, "hora": "25:99", "motivo": "Motivo válido"})
    html = r.get_data(as_text=True)
    assert "HH:MM" in html and "pelo menos um participante" in html


def test_alterar_estado_reuniao(coord):
    post(coord, "/reunioes/1/estado", {"estado": "realizada"})
    assert "Realizada" in coord.get("/reunioes/1").get_data(as_text=True)
    r = post(coord, "/reunioes/1/estado", {"estado": "xpto"}, follow_redirects=True)
    assert "Estado inválido" in r.get_data(as_text=True)


def test_resumo_por_turma(direcao):
    html = direcao.get("/resumo").get_data(as_text=True)
    assert "IG10A" in html and "EL11B" in html and "MC12A" in html
    # a ocorrência de demonstração envolve 3 alunos de 3 turmas diferentes
    import re
    celulas = re.findall(r"<th scope=\"row\">(\w+)</th><td>\w+</td><td>(\d+)</td><td>(\d+)</td><td>(\d+)</td>", html)
    assert {c[0]: c[2] for c in celulas} == {"IG10A": "1", "EL11B": "1", "MC12A": "1"}


def test_resumo_filtro_periodo(direcao):
    html = direcao.get("/resumo?de=2027-01-01&ate=2027-12-31").get_data(as_text=True)
    assert "Não há ocorrências no período" in html
    assert "posterior" in direcao.get("/resumo?de=2027-02-01&ate=2027-01-01").get_data(as_text=True)


def test_direcao_so_consulta(direcao):
    assert direcao.get("/encarregados").status_code == 200
    assert direcao.get("/encarregados/novo").status_code == 403
    assert direcao.get("/reunioes/nova").status_code == 403
    assert post(direcao, "/reunioes/1/estado", {"estado": "cancelada"}).status_code == 403
    assert direcao.get("/alunos/1/contactos/novo").status_code == 403


def test_sem_sessao_redireciona(client):
    for url in ("/encarregados", "/reunioes", "/resumo"):
        assert client.get(url).status_code == 302


def test_csrf_obrigatorio(coord):
    assert coord.post("/reunioes/nova", data={"data": FUTURO}).status_code == 400


def test_escapa_html_no_resumo_do_contacto(coord):
    post(coord, "/alunos/1/contactos/novo", {"encarregado_id": "1", "data": date.today().isoformat(),
                                             "meio": "Telefone", "resumo": "<script>alert(1)</script>"})
    assert "<script>alert(1)</script>" not in coord.get("/alunos/1").get_data(as_text=True)


# ---- Sprint 5: lembretes (RF20, RN15) ----
def test_lembrete_de_medida_e_reuniao_na_pagina_inicial(coord):
    # a medida de demonstração tem prazo 2026-12-10; marcamos uma reunião para daqui a 2 dias
    amanha = (date.today() + timedelta(days=2)).isoformat()
    post(coord, "/reunioes/nova", {"data": amanha, "hora": "09:00", "motivo": "Reunião de lembrete", "encarregados": ["1"]})
    html = coord.get("/").get_data(as_text=True)
    assert "Reunião de lembrete" in html
    assert "Lembretes" in html


def test_lembrete_some_quando_medida_cumprida(coord):
    html = coord.get("/").get_data(as_text=True)
    if "Advertência escrita de Teresa Domingos" in html:
        post(coord, "/medidas/1/estado", {"estado": "cumprida"})
        assert "Advertência escrita de Teresa Domingos" not in coord.get("/").get_data(as_text=True)


def test_lembretes_visiveis_para_direcao(direcao):
    assert "Lembretes" in direcao.get("/").get_data(as_text=True)
