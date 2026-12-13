"""Sprint 4: agendamento e consulta de reuniões de acompanhamento."""
import re
from datetime import date

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import WRITE_ROLES, login_required, role_required
from .db import get_db
from .escola import agrupar_alunos
from .ocorrencias import _data, _ids

bp = Blueprint("reunioes", __name__)

ESTADOS_REUNIAO = {"agendada": "Agendada", "realizada": "Realizada", "cancelada": "Cancelada"}
_HORA = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


@bp.route("/reunioes")
@login_required
def listar():
    db = get_db()
    hoje = date.today().isoformat()
    base = ("SELECT r.id, r.data, r.hora, r.local, r.motivo, r.estado, "
            "(SELECT count(*) FROM reuniao_encarregado WHERE reuniao_id = r.id) + "
            "(SELECT count(*) FROM reuniao_aluno WHERE reuniao_id = r.id) AS participantes FROM reuniao r ")
    proximas = db.execute(base + "WHERE r.data >= ? AND r.estado = 'agendada' ORDER BY r.data, r.hora", (hoje,)).fetchall()
    outras = db.execute(base + "WHERE NOT (r.data >= ? AND r.estado = 'agendada') ORDER BY r.data DESC, r.hora DESC",
                        (hoje,)).fetchall()
    return render_template("reunioes.html", proximas=proximas, outras=outras, estados=ESTADOS_REUNIAO)


def _participantes(db):
    encs = db.execute("SELECT id, nome FROM encarregado ORDER BY nome").fetchall()
    return encs, agrupar_alunos(db)


@bp.route("/reunioes/nova", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def nova():
    db = get_db()
    v = {"data": "", "hora": "", "local": "", "motivo": ""}
    enc_ids, aluno_ids, erros = [], [], []
    if request.method == "POST":
        v = {c: request.form.get(c, "").strip() for c in v}
        enc_ids, aluno_ids = _ids(request.form, "encarregados"), _ids(request.form, "alunos")
        d = _data(v["data"])
        if d is None:
            erros.append(("data", "Indique a data da reunião."))
        elif d < date.today():
            erros.append(("data", "A reunião não pode ser agendada numa data que já passou."))  # RN14
        if not _HORA.match(v["hora"]):
            erros.append(("hora", "Indique a hora no formato HH:MM."))
        if len(v["motivo"]) < 5:
            erros.append(("motivo", "Indique o motivo (mínimo de 5 caracteres)."))
        elif len(v["motivo"]) > 500:
            erros.append(("motivo", "O motivo pode ter no máximo 500 caracteres."))
        if len(v["local"]) > 80:
            erros.append(("local", "O local pode ter no máximo 80 caracteres."))
        validos_e = {r["id"] for r in db.execute("SELECT id FROM encarregado")}
        validos_a = {r["id"] for r in db.execute("SELECT id FROM aluno")}
        if not enc_ids and not aluno_ids:
            erros.append(("participantes", "Escolha pelo menos um participante."))
        elif not set(enc_ids) <= validos_e or not set(aluno_ids) <= validos_a:
            erros.append(("participantes", "Há participantes escolhidos que não existem."))
        if not erros:
            cur = db.execute("INSERT INTO reuniao (data, hora, local, motivo, registado_por) VALUES (?, ?, ?, ?, ?)",
                             (v["data"], v["hora"], v["local"] or None, v["motivo"], g.user["id"]))
            for i in set(enc_ids):
                db.execute("INSERT INTO reuniao_encarregado (reuniao_id, encarregado_id) VALUES (?, ?)", (cur.lastrowid, i))
            for i in set(aluno_ids):
                db.execute("INSERT INTO reuniao_aluno (reuniao_id, aluno_id) VALUES (?, ?)", (cur.lastrowid, i))
            db.commit()
            flash("Reunião agendada com sucesso.")
            return redirect(url_for("reunioes.detalhe", reuniao_id=cur.lastrowid))
    encs, grupos = _participantes(db)
    return render_template("reuniao_form.html", v=v, enc_ids=enc_ids, aluno_ids=aluno_ids, erros=erros,
                           encs=encs, grupos=grupos)


@bp.route("/reunioes/<int:reuniao_id>")
@login_required
def detalhe(reuniao_id):
    db = get_db()
    r = db.execute("SELECT * FROM reuniao WHERE id = ?", (reuniao_id,)).fetchone()
    if r is None:
        abort(404)
    encs = db.execute("SELECT e.id, e.nome FROM reuniao_encarregado re JOIN encarregado e ON e.id = re.encarregado_id "
                      "WHERE re.reuniao_id = ? ORDER BY e.nome", (reuniao_id,)).fetchall()
    alunos = db.execute("SELECT a.id, a.nome FROM reuniao_aluno ra JOIN aluno a ON a.id = ra.aluno_id "
                        "WHERE ra.reuniao_id = ? ORDER BY a.nome", (reuniao_id,)).fetchall()
    return render_template("reuniao.html", r=r, encs=encs, alunos=alunos, estados=ESTADOS_REUNIAO)


@bp.route("/reunioes/<int:reuniao_id>/estado", methods=("POST",))
@role_required(*WRITE_ROLES)
def estado(reuniao_id):
    db = get_db()
    if db.execute("SELECT id FROM reuniao WHERE id = ?", (reuniao_id,)).fetchone() is None:
        abort(404)
    novo = request.form.get("estado", "")
    if novo not in ESTADOS_REUNIAO:
        flash("Estado inválido. Escolha uma das opções da lista.")
    else:
        db.execute("UPDATE reuniao SET estado = ? WHERE id = ?", (novo, reuniao_id))
        db.commit()
        flash(f"Reunião marcada como «{ESTADOS_REUNIAO[novo]}».")
    return redirect(url_for("reunioes.detalhe", reuniao_id=reuniao_id))
