"""Sprint 4: resumo de ocorrências por turma e por período (cenário 3 do enunciado)."""
from flask import Blueprint, render_template, request

from .auth import login_required
from .db import get_db
from .ocorrencias import _data

bp = Blueprint("resumo", __name__)


@bp.route("/resumo")
@login_required
def por_turma():
    db = get_db()
    de, ate = request.args.get("de", "").strip(), request.args.get("ate", "").strip()
    erro = None
    if de and _data(de) is None or ate and _data(ate) is None:
        erro, de, ate = "Indique datas válidas.", "", ""
    elif de and ate and de > ate:
        erro, de, ate = "A data inicial não pode ser posterior à data final.", "", ""
    filtro, args = "", []
    if de:
        filtro += " AND o.data >= ?"; args.append(de)
    if ate:
        filtro += " AND o.data <= ?"; args.append(ate)
    # Uma ocorrência conta uma vez por turma, mesmo que tenha vários alunos da mesma turma
    linhas = db.execute(
        "SELECT t.id, t.nome, t.turno, "
        "(SELECT count(*) FROM aluno WHERE turma_id = t.id) AS alunos, "
        "count(DISTINCT o.id) AS ocorrencias, "
        "count(DISTINCT m.id) AS medidas "
        "FROM turma t LEFT JOIN aluno a ON a.turma_id = t.id "
        "LEFT JOIN ocorrencia_aluno oa ON oa.aluno_id = a.id AND oa.papel = 'envolvido' "
        "LEFT JOIN ocorrencia o ON o.id = oa.ocorrencia_id " + ("AND 1=1" + filtro if filtro else "") + " "
        "LEFT JOIN medida m ON m.aluno_id = a.id AND m.ocorrencia_id = o.id "
        "GROUP BY t.id ORDER BY t.nome", args).fetchall()
    tipos = db.execute(
        "SELECT t.nome AS turma, o.tipo, count(DISTINCT o.id) AS n FROM turma t "
        "JOIN aluno a ON a.turma_id = t.id JOIN ocorrencia_aluno oa ON oa.aluno_id = a.id AND oa.papel = 'envolvido' "
        "JOIN ocorrencia o ON o.id = oa.ocorrencia_id WHERE 1=1" + filtro +
        " GROUP BY t.id, o.tipo ORDER BY t.nome, n DESC", args).fetchall()
    return render_template("resumo.html", linhas=linhas, tipos=tipos, de=de, ate=ate, erro=erro)
