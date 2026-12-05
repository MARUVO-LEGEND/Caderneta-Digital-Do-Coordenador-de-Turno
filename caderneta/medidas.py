"""Sprint 3: medidas aplicadas aos alunos e acompanhamento do cumprimento."""
from datetime import date

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import WRITE_ROLES, role_required
from .db import get_db
from .ocorrencias import ESTADOS, _data, _ocorrencia_ou_404

bp = Blueprint("medidas", __name__)

TIPOS_MEDIDA = ("Advertência verbal", "Advertência escrita", "Suspensão",
                "Trabalho comunitário", "Reparação do dano", "Reunião com o encarregado", "Outra")


@bp.route("/ocorrencias/<int:oc_id>/medidas/nova", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def medida_nova(oc_id):
    db = get_db()
    oc = _ocorrencia_ou_404(db, oc_id)
    envolvidos = db.execute(
        "SELECT a.id, a.nome FROM ocorrencia_aluno oa JOIN aluno a ON a.id = oa.aluno_id "
        "WHERE oa.ocorrencia_id = ? AND oa.papel = 'envolvido' ORDER BY a.nome", (oc_id,)).fetchall()
    erros, v = [], {"aluno_id": "", "tipo": "", "descricao": "", "data_decisao": date.today().isoformat(),
                    "prazo": "", "estado": "por_cumprir"}
    if request.method == "POST":
        for campo in v:
            v[campo] = request.form.get(campo, "").strip()
        if not v["aluno_id"].isdigit() or int(v["aluno_id"]) not in {e["id"] for e in envolvidos}:
            erros.append(("aluno_id", "Escolha um dos alunos envolvidos nesta ocorrência."))
        if v["tipo"] not in TIPOS_MEDIDA:
            erros.append(("tipo", "Escolha o tipo de medida."))
        if len(v["descricao"]) < 5:
            erros.append(("descricao", "Descreva a medida (mínimo de 5 caracteres)."))
        elif len(v["descricao"]) > 2000:
            erros.append(("descricao", "A descrição pode ter no máximo 2000 caracteres."))
        decisao = _data(v["data_decisao"])
        if decisao is None:
            erros.append(("data_decisao", "Indique a data da decisão."))
        elif decisao < _data(oc["data"]):
            erros.append(("data_decisao", "A decisão não pode ser anterior à data da ocorrência."))
        if v["prazo"]:
            prazo = _data(v["prazo"])
            if prazo is None:
                erros.append(("prazo", "Indique um prazo válido ou deixe o campo vazio."))
            elif decisao and prazo < decisao:
                erros.append(("prazo", "O prazo não pode ser anterior à data da decisão."))
        if v["estado"] not in ESTADOS:
            erros.append(("estado", "Escolha o estado da medida."))
        if not erros:
            cumprimento = date.today().isoformat() if v["estado"] == "cumprida" else None
            db.execute(
                "INSERT INTO medida (ocorrencia_id, aluno_id, tipo, descricao, data_decisao, prazo, estado, "
                "data_cumprimento, registado_por) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (oc_id, int(v["aluno_id"]), v["tipo"], v["descricao"], v["data_decisao"], v["prazo"] or None,
                 v["estado"], cumprimento, g.user["id"]))
            db.commit()
            flash("Medida registada com sucesso.")
            return redirect(url_for("ocorrencias.detalhe", oc_id=oc_id))
    return render_template("medida_form.html", oc=oc, envolvidos=envolvidos, erros=erros, v=v,
                           tipos=TIPOS_MEDIDA, estados=ESTADOS)


@bp.route("/medidas/<int:medida_id>/estado", methods=("POST",))
@role_required(*WRITE_ROLES)
def medida_estado(medida_id):
    db = get_db()
    m = db.execute("SELECT id, ocorrencia_id FROM medida WHERE id = ?", (medida_id,)).fetchone()
    if m is None:
        abort(404)
    estado = request.form.get("estado", "")
    if estado not in ESTADOS:
        flash("Estado inválido. Escolha uma das opções da lista.")
    else:
        cumprimento = date.today().isoformat() if estado == "cumprida" else None
        db.execute("UPDATE medida SET estado = ?, data_cumprimento = ? WHERE id = ?",
                   (estado, cumprimento, medida_id))
        db.commit()
        flash(f"Estado da medida actualizado para «{ESTADOS[estado]}».")
    return redirect(url_for("ocorrencias.detalhe", oc_id=m["ocorrencia_id"]))
