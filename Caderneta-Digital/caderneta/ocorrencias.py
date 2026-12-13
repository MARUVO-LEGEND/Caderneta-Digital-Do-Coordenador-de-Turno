"""Sprint 3: ocorrências (vários alunos, testemunhas e intervenientes)."""
import re
from datetime import date

from flask import Blueprint, abort, flash, g, redirect, render_template, request, url_for

from .auth import WRITE_ROLES, login_required, role_required
from .db import get_db
from .escola import agrupar_alunos

bp = Blueprint("ocorrencias", __name__)

TIPOS_OCORRENCIA = ("Indisciplina", "Agressão", "Falta de respeito", "Danos materiais", "Outra")
ESTADOS = {"por_cumprir": "Por cumprir", "em_cumprimento": "Em cumprimento", "cumprida": "Cumprida"}
MAX_PESSOAS = 20


def _data(valor):
    try:
        return date.fromisoformat(valor)
    except (TypeError, ValueError):
        return None


def _ids(form, nome):
    return [int(x) for x in form.getlist(nome) if x.isdigit()]


def _ler_pessoas(texto, tipo, campo, rotulo, erros):
    """Cada linha: «Nome; Função» (a função é opcional)."""
    pessoas = []
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    if len(linhas) > MAX_PESSOAS:
        erros.append((campo, f"{rotulo}: no máximo {MAX_PESSOAS} pessoas."))
        linhas = linhas[:MAX_PESSOAS]
    for linha in linhas:
        nome, _, funcao = linha.partition(";")
        nome, funcao = nome.strip(), funcao.strip()
        if not nome or len(nome) > 100 or len(funcao) > 100:
            erros.append((campo, f"{rotulo}: a linha «{linha[:30]}» deve ter o formato «Nome; Função» "
                                 "(até 100 caracteres em cada parte)."))
        else:
            pessoas.append((tipo, nome, funcao))
    return pessoas


def _ler_ocorrencia(form, ids_validos):
    v = {
        "data": form.get("data", "").strip(),
        "hora": form.get("hora", "").strip(),
        "local": form.get("local", "").strip(),
        "tipo": form.get("tipo", "").strip(),
        "descricao": form.get("descricao", "").strip(),
        "testemunhas": form.get("testemunhas", ""),
        "intervenientes": form.get("intervenientes", ""),
        "envolvidos": _ids(form, "envolvidos"),
        "alunos_testemunhas": _ids(form, "alunos_testemunhas"),
    }
    erros = []
    d = _data(v["data"])
    if d is None:
        erros.append(("data", "Indique a data da ocorrência."))
    elif d > date.today():
        erros.append(("data", "A data da ocorrência não pode ser no futuro."))
    if v["hora"] and not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", v["hora"]):
        erros.append(("hora", "A hora deve ter o formato HH:MM, por exemplo 10:15."))
    if v["tipo"] not in TIPOS_OCORRENCIA:
        erros.append(("tipo", "Escolha o tipo de ocorrência."))
    if len(v["local"]) > 100:
        erros.append(("local", "O local pode ter no máximo 100 caracteres."))
    if len(v["descricao"]) < 10:
        erros.append(("descricao", "Descreva o que aconteceu (mínimo de 10 caracteres)."))
    elif len(v["descricao"]) > 4000:
        erros.append(("descricao", "A descrição pode ter no máximo 4000 caracteres."))
    if not v["envolvidos"]:
        erros.append(("envolvidos", "Seleccione pelo menos um aluno envolvido."))
    todos = set(v["envolvidos"]) | set(v["alunos_testemunhas"])
    if not todos <= ids_validos:
        erros.append(("envolvidos", "Foi seleccionado um aluno que não existe."))
    if set(v["envolvidos"]) & set(v["alunos_testemunhas"]):
        erros.append(("alunos_testemunhas", "Um aluno não pode ser envolvido e testemunha ao mesmo tempo."))
    pessoas = _ler_pessoas(v["testemunhas"], "testemunha", "testemunhas", "Testemunhas", erros)
    pessoas += _ler_pessoas(v["intervenientes"], "interveniente", "intervenientes", "Intervenientes", erros)
    v["pessoas"] = pessoas
    return v, erros


def _guardar_ligacoes(db, oc_id, v):
    db.execute("DELETE FROM ocorrencia_aluno WHERE ocorrencia_id = ?", (oc_id,))
    db.execute("DELETE FROM ocorrencia_pessoa WHERE ocorrencia_id = ?", (oc_id,))
    for aluno_id in dict.fromkeys(v["envolvidos"]):
        db.execute("INSERT INTO ocorrencia_aluno (ocorrencia_id, aluno_id, papel) VALUES (?, ?, 'envolvido')",
                   (oc_id, aluno_id))
    for aluno_id in dict.fromkeys(v["alunos_testemunhas"]):
        db.execute("INSERT INTO ocorrencia_aluno (ocorrencia_id, aluno_id, papel) VALUES (?, ?, 'testemunha')",
                   (oc_id, aluno_id))
    for tipo, nome, funcao in v["pessoas"]:
        db.execute("INSERT INTO ocorrencia_pessoa (ocorrencia_id, nome, funcao, tipo) VALUES (?, ?, ?, ?)",
                   (oc_id, nome, funcao or None, tipo))


def _ids_alunos(db):
    return {r["id"] for r in db.execute("SELECT id FROM aluno").fetchall()}


def _ocorrencia_ou_404(db, oc_id):
    oc = db.execute("SELECT o.*, u.nome AS autor FROM ocorrencia o "
                    "JOIN utilizador u ON u.id = o.registado_por WHERE o.id = ?", (oc_id,)).fetchone()
    if oc is None:
        abort(404)
    return oc


@bp.route("/ocorrencias")
@login_required
def listar():
    db = get_db()
    q = request.args.get("q", "").strip()
    turma_id = request.args.get("turma", "")
    sql = ("SELECT o.id, o.data, o.tipo, o.descricao, "
           "(SELECT group_concat(a.nome, ', ') FROM ocorrencia_aluno oa JOIN aluno a ON a.id = oa.aluno_id "
           " WHERE oa.ocorrencia_id = o.id AND oa.papel = 'envolvido') AS alunos, "
           "(SELECT count(*) FROM medida m WHERE m.ocorrencia_id = o.id) AS n_medidas "
           "FROM ocorrencia o WHERE 1 = 1")
    params = []
    if q:
        sql += (" AND (o.descricao LIKE ? OR EXISTS (SELECT 1 FROM ocorrencia_aluno oa JOIN aluno a "
                "ON a.id = oa.aluno_id WHERE oa.ocorrencia_id = o.id AND a.nome LIKE ?))")
        params += [f"%{q}%", f"%{q}%"]
    if turma_id.isdigit():
        sql += (" AND EXISTS (SELECT 1 FROM ocorrencia_aluno oa JOIN aluno a ON a.id = oa.aluno_id "
                "WHERE oa.ocorrencia_id = o.id AND a.turma_id = ?)")
        params.append(int(turma_id))
    sql += " ORDER BY o.data DESC, o.id DESC"
    lista = db.execute(sql, params).fetchall()
    turmas = db.execute("SELECT id, nome FROM turma ORDER BY nome").fetchall()
    return render_template("ocorrencias.html", ocorrencias=lista, turmas=turmas, q=q, turma_id=turma_id)


@bp.route("/ocorrencias/nova", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def nova():
    db = get_db()
    erros, v = [], {"data": date.today().isoformat(), "hora": "", "local": "", "tipo": "", "descricao": "",
                    "testemunhas": "", "intervenientes": "", "envolvidos": [], "alunos_testemunhas": []}
    if request.method == "POST":
        v, erros = _ler_ocorrencia(request.form, _ids_alunos(db))
        if not erros:
            cur = db.execute(
                "INSERT INTO ocorrencia (data, hora, local, tipo, descricao, registado_por) VALUES (?, ?, ?, ?, ?, ?)",
                (v["data"], v["hora"] or None, v["local"] or None, v["tipo"], v["descricao"], g.user["id"]))
            _guardar_ligacoes(db, cur.lastrowid, v)
            db.commit()
            flash("Ocorrência registada com sucesso.")
            return redirect(url_for("ocorrencias.detalhe", oc_id=cur.lastrowid))
    return render_template("ocorrencia_form.html", titulo="Registar ocorrência", erros=erros, v=v,
                           grupos=agrupar_alunos(db), tipos=TIPOS_OCORRENCIA)


@bp.route("/ocorrencias/<int:oc_id>/editar", methods=("GET", "POST"))
@role_required(*WRITE_ROLES)
def editar(oc_id):
    db = get_db()
    oc = _ocorrencia_ou_404(db, oc_id)
    if request.method == "POST":
        v, erros = _ler_ocorrencia(request.form, _ids_alunos(db))
        com_medida = {r["aluno_id"] for r in db.execute(
            "SELECT DISTINCT aluno_id FROM medida WHERE ocorrencia_id = ?", (oc_id,)).fetchall()}
        if not erros and not com_medida <= set(v["envolvidos"]):
            erros.append(("envolvidos", "Não pode retirar um aluno que já tem medidas registadas nesta ocorrência."))
        if not erros:
            db.execute("UPDATE ocorrencia SET data = ?, hora = ?, local = ?, tipo = ?, descricao = ? WHERE id = ?",
                       (v["data"], v["hora"] or None, v["local"] or None, v["tipo"], v["descricao"], oc_id))
            _guardar_ligacoes(db, oc_id, v)
            db.commit()
            flash("Ocorrência actualizada.")
            return redirect(url_for("ocorrencias.detalhe", oc_id=oc_id))
    else:
        alunos = db.execute("SELECT aluno_id, papel FROM ocorrencia_aluno WHERE ocorrencia_id = ?", (oc_id,)).fetchall()
        pessoas = db.execute("SELECT nome, funcao, tipo FROM ocorrencia_pessoa WHERE ocorrencia_id = ? ORDER BY id",
                             (oc_id,)).fetchall()

        def texto(tipo):
            return "\n".join(f"{p['nome']}; {p['funcao']}" if p["funcao"] else p["nome"]
                             for p in pessoas if p["tipo"] == tipo)
        v = {"data": oc["data"], "hora": oc["hora"] or "", "local": oc["local"] or "", "tipo": oc["tipo"],
             "descricao": oc["descricao"], "testemunhas": texto("testemunha"),
             "intervenientes": texto("interveniente"),
             "envolvidos": [a["aluno_id"] for a in alunos if a["papel"] == "envolvido"],
             "alunos_testemunhas": [a["aluno_id"] for a in alunos if a["papel"] == "testemunha"]}
        erros = []
    return render_template("ocorrencia_form.html", titulo=f"Editar ocorrência n.º {oc_id}", erros=erros, v=v,
                           grupos=agrupar_alunos(db), tipos=TIPOS_OCORRENCIA)


@bp.route("/ocorrencias/<int:oc_id>")
@login_required
def detalhe(oc_id):
    db = get_db()
    oc = _ocorrencia_ou_404(db, oc_id)
    alunos = db.execute(
        "SELECT a.id, a.numero, a.nome, t.nome AS turma, oa.papel FROM ocorrencia_aluno oa "
        "JOIN aluno a ON a.id = oa.aluno_id JOIN turma t ON t.id = a.turma_id "
        "WHERE oa.ocorrencia_id = ? ORDER BY a.nome", (oc_id,)).fetchall()
    pessoas = db.execute("SELECT nome, funcao, tipo FROM ocorrencia_pessoa WHERE ocorrencia_id = ? ORDER BY id",
                         (oc_id,)).fetchall()
    medidas = db.execute(
        "SELECT m.*, a.nome AS aluno FROM medida m JOIN aluno a ON a.id = m.aluno_id "
        "WHERE m.ocorrencia_id = ? ORDER BY m.id", (oc_id,)).fetchall()
    return render_template("ocorrencia.html", oc=oc, alunos=alunos, pessoas=pessoas, medidas=medidas,
                           estados=ESTADOS)
