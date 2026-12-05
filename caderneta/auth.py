"""Autenticação por palavra-passe e acesso por perfil."""
import functools

from flask import (Blueprint, abort, flash, g, redirect, render_template,
                   request, session, url_for)
from werkzeug.security import check_password_hash

from .db import get_db

bp = Blueprint("auth", __name__)

# Perfis que podem criar e alterar registos. A direcção só consulta.
WRITE_ROLES = ("admin", "coordenador")


@bp.before_app_request
def carregar_utilizador():
    user_id = session.get("user_id")
    g.user = None
    if user_id is not None:
        g.user = get_db().execute(
            "SELECT id, nome, email, perfil FROM utilizador WHERE id = ?", (user_id,)
        ).fetchone()


def login_required(view):
    @functools.wraps(view)
    def wrapped(**kwargs):
        if g.user is None:
            return redirect(url_for("auth.login", next=request.path))
        return view(**kwargs)
    return wrapped


def role_required(*perfis):
    def decorator(view):
        @functools.wraps(view)
        def wrapped(**kwargs):
            if g.user is None:
                return redirect(url_for("auth.login", next=request.path))
            if g.user["perfil"] not in perfis:
                abort(403)
            return view(**kwargs)
        return wrapped
    return decorator


def _destino_seguro(destino):
    return destino if destino and destino.startswith("/") and not destino.startswith("//") else None


@bp.route("/login", methods=("GET", "POST"))
def login():
    if g.user is not None:
        return redirect(url_for("escola.index"))
    erro = None
    email = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute("SELECT * FROM utilizador WHERE email = ?", (email,)).fetchone()
        if user is None or not check_password_hash(user["password_hash"], password):
            erro = "O e-mail ou a palavra-passe estão incorrectos. Verifique os dados e tente novamente."
        else:
            session.clear()
            session["user_id"] = user["id"]
            return redirect(_destino_seguro(request.args.get("next")) or url_for("escola.index"))
    return render_template("login.html", erro=erro, email=email)


@bp.route("/logout", methods=("POST",))
def logout():
    session.clear()
    flash("Sessão terminada.")
    return redirect(url_for("auth.login"))
