"""Sprint 4: encarregados de educação e registo dos contactos com eles."""
import re
from datetime import date

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import WRITE_ROLES, login_required, role_required
from .db import get_db
from .escola import agrupar_alunos
from .ocorrencias import _data

bp = Blueprint("encarregados", __name__)

MEIOS = ("Telefone", "Presencial", "Mensagem", "Carta")
_TELEFONE = re.compile(r"^[0-9+ ]{9,16}$")
_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _encarregado_ou_404(db, enc_id):
    e = db.execute("SELECT * FROM encarregado WHERE id = ?", (enc_id,)).fetchone()
    if e is None:
        abort(404)
    return e


def _ler_encarregado(form, db):
    v = {c: form.get(c, "").strip() for c in ("nome", "telefone", "email")}
    ids = [int(x) for x in form.getlist("educandos") if x.isdigit()]
    existentes = {r["id"] for r in db.execute("SELECT id FROM aluno")}
    erros = []
    if not v["nome"] or len(v["nome"]) > 80:
        erros.append(("nome", "Indique o nome do encarregado (até 80 caracteres)."))
    if not _TELEFONE.match(v["telefone"]):
        erros.append(("telefone", "Indique um telefone com 9 a 16 algarismos."))
    if v["email"] and not _EMAIL.match(v["email"]):
        erros.append(("email", "Indique um e-mail válido ou deixe o campo vazio."))
    if not ids:
        erros.append(("educandos", "Escolha pelo menos um educando."))
    elif not set(ids) <= existentes:
        erros.append(("educandos", "Há alunos escolhidos que não existem."))
    return v, ids, erros


def _guardar_educandos(db, enc_id, ids):
    db.execute("DELETE FROM aluno_encarregado WHERE encarregado_id = ?", (enc_id,))
    for aluno_id in ids:
        db.execute("INSERT INTO aluno_encarregado (aluno_id, encarregado_id) VALUES (?, ?)", (aluno_id, enc_id))


@bp.route("/encarregados")
@login_required
def listar():
    db = get_db()
    q = request.args.get("q", "").strip()
    sql = ("SELECT e.id, e.nome, e.telefone, "
           "(SELECT group_concat(a.nome, ', ') FROM aluno_encarregado ae JOIN aluno a ON a.id = ae.aluno_id "
           " WHERE ae.encarregado_id = e.id) AS educandos FROM encarregado e")
    args = ()
    if q:
        sql += " WHERE e.nome LIKE ?"
        args = (f"%{q}%",)
    linhas = db.execute(sql + " ORDER BY e.nome", args).fetchall()
    return render_template("encarregados.html", linhas=linhas, q=q)


@bp.route("/encarregados/novo", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def novo():
    db = get_db()
    v, ids, erros = {"nome": "", "telefone": "", "email": ""}, [], []
    if request.method == "POST":
        v, ids, erros = _ler_encarregado(request.form, db)
        if not erros:
            cur = db.execute("INSERT INTO encarregado (nome, telefone, email) VALUES (?, ?, ?)",
                             (v["nome"], v["telefone"], v["email"] or None))
            _guardar_educandos(db, cur.lastrowid, ids)
            db.commit()
            flash("Encarregado registado com sucesso.")
            return redirect(url_for("encarregados.ficha", enc_id=cur.lastrowid))
    return render_template("encarregado_form.html", titulo="Novo encarregado", v=v, ids=ids, erros=erros,
                           grupos=agrupar_alunos(db))


@bp.route("/encarregados/<int:enc_id>/editar", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def editar(enc_id):
    db = get_db()
    enc = _encarregado_ou_404(db, enc_id)
    v = {"nome": enc["nome"], "telefone": enc["telefone"], "email": enc["email"] or ""}
    ids = [r["aluno_id"] for r in db.execute("SELECT aluno_id FROM aluno_encarregado WHERE encarregado_id = ?", (enc_id,))]
    erros = []
    if request.method == "POST":
        v, ids, erros = _ler_encarregado(request.form, db)
        if not erros:
            db.execute("UPDATE encarregado SET nome = ?, telefone = ?, email = ? WHERE id = ?",
                       (v["nome"], v["telefone"], v["email"] or None, enc_id))
            _guardar_educandos(db, enc_id, ids)
            db.commit()
            flash("Encarregado actualizado.")
            return redirect(url_for("encarregados.ficha", enc_id=enc_id))
    return render_template("encarregado_form.html", titulo=f"Editar {enc['nome']}", v=v, ids=ids, erros=erros,
                           grupos=agrupar_alunos(db))


@bp.route("/encarregados/<int:enc_id>")
@login_required
def ficha(enc_id):
    db = get_db()
    enc = _encarregado_ou_404(db, enc_id)
    educandos = db.execute(
        "SELECT a.id, a.nome, a.numero, t.nome AS turma FROM aluno_encarregado ae JOIN aluno a ON a.id = ae.aluno_id "
        "JOIN turma t ON t.id = a.turma_id WHERE ae.encarregado_id = ? ORDER BY a.nome", (enc_id,)).fetchall()
    contactos = db.execute(
        "SELECT c.*, a.nome AS aluno FROM contacto c JOIN aluno a ON a.id = c.aluno_id "
        "WHERE c.encarregado_id = ? ORDER BY c.data DESC, c.id DESC", (enc_id,)).fetchall()
    return render_template("encarregado.html", e=enc, educandos=educandos, contactos=contactos)


@bp.route("/alunos/<int:aluno_id>/contactos/novo", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def contacto_novo(aluno_id):
    db = get_db()
    aluno = db.execute("SELECT id, nome FROM aluno WHERE id = ?", (aluno_id,)).fetchone()
    if aluno is None:
        abort(404)
    encs = db.execute(
        "SELECT e.id, e.nome FROM aluno_encarregado ae JOIN encarregado e ON e.id = ae.encarregado_id "
        "WHERE ae.aluno_id = ? ORDER BY e.nome", (aluno_id,)).fetchall()
    v, erros = {"encarregado_id": "", "data": date.today().isoformat(), "meio": "", "resumo": ""}, []
    if request.method == "POST":
        v = {c: request.form.get(c, "").strip() for c in v}
        if not v["encarregado_id"].isdigit() or int(v["encarregado_id"]) not in {e["id"] for e in encs}:
            erros.append(("encarregado_id", "Escolha um dos encarregados deste aluno."))
        d = _data(v["data"])
        if d is None:
            erros.append(("data", "Indique a data do contacto."))
        elif d > date.today():
            erros.append(("data", "A data do contacto não pode estar no futuro."))
        if v["meio"] not in MEIOS:
            erros.append(("meio", "Escolha o meio de contacto."))
        if len(v["resumo"]) < 5:
            erros.append(("resumo", "Resuma o contacto (mínimo de 5 caracteres)."))
        elif len(v["resumo"]) > 1000:
            erros.append(("resumo", "O resumo pode ter no máximo 1000 caracteres."))
        if not erros:
            db.execute("INSERT INTO contacto (aluno_id, encarregado_id, data, meio, resumo, registado_por) "
                       "VALUES (?, ?, ?, ?, ?, ?)",
                       (aluno_id, int(v["encarregado_id"]), v["data"], v["meio"], v["resumo"], g.user["id"]))
            db.commit()
            flash("Contacto registado com sucesso.")
            return redirect(url_for("escola.aluno", aluno_id=aluno_id))
    return render_template("contacto_form.html", aluno=aluno, encs=encs, v=v, erros=erros, meios=MEIOS)
