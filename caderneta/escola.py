"""Painel inicial, turmas e alunos (base das Sprints 1 e 2) e ficha do aluno."""
from datetime import date
from itertools import groupby

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import WRITE_ROLES, login_required, role_required
from .db import get_db

bp = Blueprint("escola", __name__)

TURNOS = ("Manhã", "Tarde", "Noite")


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
    return render_template("index.html", resumo=resumo, recentes=recentes)


@bp.route("/turmas", methods=("GET", "POST"))
@login_required
def turmas():
    db = get_db()
    erros, valores = [], {"nome": "", "turno": "", "curso": "", "classe": ""}
    if request.method == "POST":
        if g.user["perfil"] not in WRITE_ROLES:
            abort(403)
        for campo in valores:
            valores[campo] = request.form.get(campo, "").strip()
        if not valores["nome"] or len(valores["nome"]) > 30:
            erros.append(("nome", "Indique o nome da turma (até 30 caracteres)."))
        if valores["turno"] not in TURNOS:
            erros.append(("turno", "Escolha o turno da turma."))
        if not valores["curso"] or len(valores["curso"]) > 80:
            erros.append(("curso", "Indique o curso (até 80 caracteres)."))
        if not valores["classe"] or len(valores["classe"]) > 20:
            erros.append(("classe", "Indique a classe, por exemplo 10.ª."))
        if not erros:
            existe = db.execute(
                "SELECT 1 FROM turma WHERE nome = ? AND turno = ? AND curso = ? AND classe = ?",
                (valores["nome"], valores["turno"], valores["curso"], valores["classe"]),
            ).fetchone()
            if existe:
                erros.append(("nome", "Esta turma já existe."))
        if not erros:
            db.execute(
                "INSERT INTO turma (nome, turno, curso, classe) VALUES (?, ?, ?, ?)",
                (valores["nome"], valores["turno"], valores["curso"], valores["classe"]),
            )
            db.commit()
            flash("Turma criada com sucesso.")
            return redirect(url_for("escola.turmas"))
    lista = db.execute(
        "SELECT t.*, (SELECT count(*) FROM aluno a WHERE a.turma_id = t.id) AS n_alunos "
        "FROM turma t ORDER BY t.classe, t.nome"
    ).fetchall()
    return render_template("turmas.html", turmas=lista, erros=erros, v=valores, turnos=TURNOS)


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


@bp.route("/alunos/novo", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def aluno_novo():
    db = get_db()
    turmas_lista = db.execute("SELECT id, nome, turno FROM turma ORDER BY nome").fetchall()
    erros, valores = [], {"numero": "", "nome": "", "turma_id": ""}
    if request.method == "POST":
        for campo in valores:
            valores[campo] = request.form.get(campo, "").strip()
        if not valores["numero"] or len(valores["numero"]) > 20:
            erros.append(("numero", "Indique o número do aluno (até 20 caracteres)."))
        if not valores["nome"] or len(valores["nome"]) > 100:
            erros.append(("nome", "Indique o nome completo do aluno (até 100 caracteres)."))
        if not valores["turma_id"].isdigit() or not any(str(t["id"]) == valores["turma_id"] for t in turmas_lista):
            erros.append(("turma_id", "Escolha a turma do aluno."))
        if valores["numero"] and db.execute("SELECT 1 FROM aluno WHERE numero = ?", (valores["numero"],)).fetchone():
            erros.append(("numero", "Já existe um aluno com este número."))
        if not erros:
            db.execute("INSERT INTO aluno (numero, nome, turma_id) VALUES (?, ?, ?)",
                       (valores["numero"], valores["nome"], int(valores["turma_id"])))
            db.commit()
            flash("Aluno registado com sucesso.")
            return redirect(url_for("escola.alunos"))
    return render_template("aluno_form.html", turmas=turmas_lista, erros=erros, v=valores)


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
    return render_template("aluno.html", a=ficha, ocorrencias=ocorrencias, medidas=medidas)


def agrupar_alunos(db):
    """Alunos agrupados por turma, para as listas de caixas de selecção."""
    linhas = db.execute(
        "SELECT a.id, a.numero, a.nome, t.nome AS turma, t.turno FROM aluno a "
        "JOIN turma t ON t.id = a.turma_id ORDER BY t.nome, a.nome"
    ).fetchall()
    return [(f"{chave[0]} ({chave[1]})", list(itens))
            for chave, itens in groupby(linhas, key=lambda r: (r["turma"], r["turno"]))]
