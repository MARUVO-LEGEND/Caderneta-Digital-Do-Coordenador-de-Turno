"""Painel inicial, turmas e alunos (base das Sprints 1 e 2) e ficha do aluno."""
from datetime import date, timedelta
from itertools import groupby

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import WRITE_ROLES, login_required, role_required
from .db import get_db

bp = Blueprint("escola", __name__)

TURNOS = ("Manhã", "Tarde", "Noite")
ANTECEDENCIA_DIAS = 3


@bp.route("/")
@login_required
def index():
    db = get_db()
    hoje = date.today().isoformat()
    resumo = {
        "ocorrencias": db.execute("SELECT count(*) FROM ocorrencia").fetchone()[0],
        "alunos": db.execute("SELECT count(*) FROM aluno").fetchone()[0],
        "por_cumprir": db.execute("SELECT count(*) FROM medida WHERE estado = 'por_cumprir'").fetchone()[0],
        "em_cumprimento": db.execute("SELECT count(*) FROM medida WHERE estado = 'em_cumprimento'").fetchone()[0],
        "cumpridas": db.execute("SELECT count(*) FROM medida WHERE estado = 'cumprida'").fetchone()[0],
        "em_atraso": db.execute(
            "SELECT count(*) FROM medida WHERE estado != 'cumprida' AND prazo IS NOT NULL AND prazo < ?", (hoje,)
        ).fetchone()[0],
    }
    recentes = db.execute(
        "SELECT id, data, tipo FROM ocorrencia ORDER BY data DESC, id DESC LIMIT 5"
    ).fetchall()
    # Lembretes (RF20, RN15): avisa com ANTECEDENCIA_DIAS de antecedência, e mantém o aviso se o prazo já passou
    limite = (date.today() + timedelta(days=ANTECEDENCIA_DIAS)).isoformat()
    lembrete_medidas = db.execute(
        "SELECT m.id, m.tipo, m.prazo, m.ocorrencia_id, a.nome AS aluno FROM medida m JOIN aluno a ON a.id = m.aluno_id "
        "WHERE m.estado != 'cumprida' AND m.prazo IS NOT NULL AND m.prazo <= ? ORDER BY m.prazo", (limite,)).fetchall()
    lembrete_reunioes = db.execute(
        "SELECT id, data, hora, motivo FROM reuniao WHERE estado = 'agendada' AND data >= ? AND data <= ? "
        "ORDER BY data, hora", (hoje, limite)).fetchall()
    return render_template("index.html", resumo=resumo, recentes=recentes, hoje_iso=hoje,
                           lembrete_medidas=lembrete_medidas, lembrete_reunioes=lembrete_reunioes,
                           dias=ANTECEDENCIA_DIAS)


def _ler_turma(form):
    v = {campo: form.get(campo, "").strip() for campo in ("nome", "turno", "curso", "classe")}
    erros = []
    if not v["nome"] or len(v["nome"]) > 30:
        erros.append(("nome", "Indique o nome da turma (até 30 caracteres)."))
    if v["turno"] not in TURNOS:
        erros.append(("turno", "Escolha o turno da turma."))
    if not v["curso"] or len(v["curso"]) > 80:
        erros.append(("curso", "Indique o curso (até 80 caracteres)."))
    if not v["classe"] or len(v["classe"]) > 20:
        erros.append(("classe", "Indique a classe, por exemplo 10.ª."))
    return v, erros


def _turma_duplicada(db, v, ignorar_id=None):
    r = db.execute("SELECT id FROM turma WHERE nome = ? AND turno = ? AND curso = ? AND classe = ?",
                   (v["nome"], v["turno"], v["curso"], v["classe"])).fetchone()
    return r is not None and r["id"] != ignorar_id


@bp.route("/turmas", methods=("GET", "POST"))
@login_required
def turmas():
    db = get_db()
    erros, v = [], {"nome": "", "turno": "", "curso": "", "classe": ""}
    if request.method == "POST":
        if g.user["perfil"] not in WRITE_ROLES:
            abort(403)
        v, erros = _ler_turma(request.form)
        if not erros and _turma_duplicada(db, v):
            erros.append(("nome", "Esta turma já existe."))
        if not erros:
            db.execute("INSERT INTO turma (nome, turno, curso, classe) VALUES (?, ?, ?, ?)",
                       (v["nome"], v["turno"], v["curso"], v["classe"]))
            db.commit()
            flash("Turma criada com sucesso.")
            return redirect(url_for("escola.turmas"))
    lista = db.execute(
        "SELECT t.*, (SELECT count(*) FROM aluno a WHERE a.turma_id = t.id) AS n_alunos "
        "FROM turma t ORDER BY t.classe, t.nome"
    ).fetchall()
    return render_template("turmas.html", turmas=lista, erros=erros, v=v, turnos=TURNOS)


@bp.route("/turmas/<int:turma_id>/editar", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def turma_editar(turma_id):
    db = get_db()
    turma = db.execute("SELECT * FROM turma WHERE id = ?", (turma_id,)).fetchone()
    if turma is None:
        abort(404)
    erros, v = [], dict(turma)
    if request.method == "POST":
        v, erros = _ler_turma(request.form)
        if not erros and _turma_duplicada(db, v, ignorar_id=turma_id):
            erros.append(("nome", "Já existe outra turma igual."))
        if not erros:
            db.execute("UPDATE turma SET nome = ?, turno = ?, curso = ?, classe = ? WHERE id = ?",
                       (v["nome"], v["turno"], v["curso"], v["classe"], turma_id))
            db.commit()
            flash("Turma actualizada.")
            return redirect(url_for("escola.turmas"))
    return render_template("turma_form.html", turma=turma, erros=erros, v=v, turnos=TURNOS)


@bp.route("/alunos")
@login_required
def alunos():
    db = get_db()
    q = request.args.get("q", "").strip()
    turma_id = request.args.get("turma", "")
    sql = ("SELECT a.id, a.numero, a.nome, t.nome AS turma FROM aluno a "
           "JOIN turma t ON t.id = a.turma_id WHERE 1 = 1")
    params = []
    if q:
        sql += " AND (a.nome LIKE ? OR a.numero LIKE ?)"
        params += [f"%{q}%", f"%{q}%"]
    if turma_id.isdigit():
        sql += " AND a.turma_id = ?"
        params.append(int(turma_id))
    sql += " ORDER BY t.nome, a.nome"
    lista = db.execute(sql, params).fetchall()
    todas = db.execute("SELECT id, nome FROM turma ORDER BY nome").fetchall()
    return render_template("alunos.html", alunos=lista, turmas=todas, q=q, turma_id=turma_id)


def _ler_aluno(form, turmas_lista):
    v = {campo: form.get(campo, "").strip() for campo in ("numero", "nome", "turma_id")}
    erros = []
    if not v["numero"] or len(v["numero"]) > 20:
        erros.append(("numero", "Indique o número do aluno (até 20 caracteres)."))
    if not v["nome"] or len(v["nome"]) > 100:
        erros.append(("nome", "Indique o nome completo do aluno (até 100 caracteres)."))
    if not v["turma_id"].isdigit() or not any(str(t["id"]) == v["turma_id"] for t in turmas_lista):
        erros.append(("turma_id", "Escolha a turma do aluno."))
    return v, erros


def _numero_duplicado(db, numero, ignorar_id=None):
    r = db.execute("SELECT id FROM aluno WHERE numero = ?", (numero,)).fetchone()
    return r is not None and r["id"] != ignorar_id


@bp.route("/alunos/novo", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def aluno_novo():
    db = get_db()
    turmas_lista = db.execute("SELECT id, nome, turno FROM turma ORDER BY nome").fetchall()
    erros, v = [], {"numero": "", "nome": "", "turma_id": ""}
    if request.method == "POST":
        v, erros = _ler_aluno(request.form, turmas_lista)
        if not erros and _numero_duplicado(db, v["numero"]):
            erros.append(("numero", "Já existe um aluno com este número."))
        if not erros:
            db.execute("INSERT INTO aluno (numero, nome, turma_id) VALUES (?, ?, ?)",
                       (v["numero"], v["nome"], int(v["turma_id"])))
            db.commit()
            flash("Aluno registado com sucesso.")
            return redirect(url_for("escola.alunos"))
    return render_template("aluno_form.html", titulo="Registar aluno", botao="Guardar aluno",
                           turmas=turmas_lista, erros=erros, v=v)


@bp.route("/alunos/<int:aluno_id>/editar", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def aluno_editar(aluno_id):
    db = get_db()
    atual = db.execute("SELECT * FROM aluno WHERE id = ?", (aluno_id,)).fetchone()
    if atual is None:
        abort(404)
    turmas_lista = db.execute("SELECT id, nome, turno FROM turma ORDER BY nome").fetchall()
    erros, v = [], {"numero": atual["numero"], "nome": atual["nome"], "turma_id": str(atual["turma_id"])}
    if request.method == "POST":
        v, erros = _ler_aluno(request.form, turmas_lista)
        if not erros and _numero_duplicado(db, v["numero"], ignorar_id=aluno_id):
            erros.append(("numero", "Já existe outro aluno com este número."))
        if not erros:
            db.execute("UPDATE aluno SET numero = ?, nome = ?, turma_id = ? WHERE id = ?",
                       (v["numero"], v["nome"], int(v["turma_id"]), aluno_id))
            db.commit()
            flash("Aluno actualizado.")
            return redirect(url_for("escola.aluno", aluno_id=aluno_id))
    return render_template("aluno_form.html", titulo="Editar aluno", botao="Guardar alterações",
                           turmas=turmas_lista, erros=erros, v=v)


@bp.route("/alunos/<int:aluno_id>")
@login_required
def aluno(aluno_id):
    """Ficha do aluno com o histórico de ocorrências e medidas."""
    db = get_db()
    ficha = db.execute(
        "SELECT a.*, t.nome AS turma, t.turno, t.curso, t.classe FROM aluno a "
        "JOIN turma t ON t.id = a.turma_id WHERE a.id = ?", (aluno_id,)
    ).fetchone()
    if ficha is None:
        abort(404)
    ocorrencias = db.execute(
        "SELECT o.id, o.data, o.tipo, o.descricao, oa.papel FROM ocorrencia_aluno oa "
        "JOIN ocorrencia o ON o.id = oa.ocorrencia_id WHERE oa.aluno_id = ? "
        "ORDER BY o.data DESC, o.id DESC", (aluno_id,)
    ).fetchall()
    medidas = db.execute(
        "SELECT m.*, o.data AS data_ocorrencia FROM medida m "
        "JOIN ocorrencia o ON o.id = m.ocorrencia_id WHERE m.aluno_id = ? "
        "ORDER BY m.data_decisao DESC, m.id DESC", (aluno_id,)
    ).fetchall()
    encarregados = db.execute(
        "SELECT e.id, e.nome, e.telefone FROM aluno_encarregado ae JOIN encarregado e ON e.id = ae.encarregado_id "
        "WHERE ae.aluno_id = ? ORDER BY e.nome", (aluno_id,)).fetchall()
    contactos = db.execute(
        "SELECT c.data, c.meio, c.resumo, e.nome AS encarregado FROM contacto c JOIN encarregado e ON e.id = c.encarregado_id "
        "WHERE c.aluno_id = ? ORDER BY c.data DESC, c.id DESC", (aluno_id,)).fetchall()
    return render_template("aluno.html", a=ficha, ocorrencias=ocorrencias, medidas=medidas,
                           encarregados=encarregados, contactos=contactos)


def agrupar_alunos(db):
    """Alunos agrupados por turma, para as listas de caixas de selecção."""
    linhas = db.execute(
        "SELECT a.id, a.numero, a.nome, t.nome AS turma, t.turno FROM aluno a "
        "JOIN turma t ON t.id = a.turma_id ORDER BY t.nome, a.nome"
    ).fetchall()
    return [(f"{chave[0]} ({chave[1]})", list(itens))
            for chave, itens in groupby(linhas, key=lambda r: (r["turma"], r["turno"]))]
