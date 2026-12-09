"""Caderneta Digital do Coordenador de Turno."""
import hmac
import os
import secrets
from datetime import date

from flask import Flask, abort, g, render_template, request, session


def create_app(config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "chave-apenas-para-desenvolvimento-local"),
        DATABASE=os.path.join(app.instance_path, "caderneta.sqlite"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if config:
        app.config.update(config)
    os.makedirs(app.instance_path, exist_ok=True)

    from . import auth, db, encarregados, escola, medidas, ocorrencias, reunioes, resumo
    db.init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(escola.bp)
    app.register_blueprint(ocorrencias.bp)
    app.register_blueprint(medidas.bp)
    app.register_blueprint(encarregados.bp)
    app.register_blueprint(reunioes.bp)
    app.register_blueprint(resumo.bp)

    @app.before_request
    def proteger_csrf():
        if request.method == "POST":
            esperado = session.get("csrf", "")
            recebido = request.form.get("csrf_token", "")
            if not esperado or not hmac.compare_digest(esperado.encode(), recebido.encode()):
                abort(400)

    @app.context_processor
    def contexto():
        if "csrf" not in session:
            session["csrf"] = secrets.token_urlsafe(32)
        user = g.get("user")
        return {
            "csrf_token": session["csrf"],
            "pode_escrever": bool(user and user["perfil"] in auth.WRITE_ROLES),
            "hoje": date.today().isoformat(),
        }

    @app.template_filter("data_pt")
    def data_pt(valor):
        try:
            return date.fromisoformat(valor).strftime("%d/%m/%Y")
        except (TypeError, ValueError):
            return valor or ""

    @app.errorhandler(400)
    def erro_400(_e):
        return render_template("erro.html", titulo="Pedido inválido",
                               mensagem="O formulário expirou ou é inválido. Volte atrás, recarregue a página e tente novamente."), 400

    @app.errorhandler(403)
    def erro_403(_e):
        return render_template("erro.html", titulo="Acesso não permitido",
                               mensagem="O seu perfil não tem permissão para esta acção."), 403

    @app.errorhandler(404)
    def erro_404(_e):
        return render_template("erro.html", titulo="Página não encontrada",
                               mensagem="O endereço pedido não existe."), 404

    return app
