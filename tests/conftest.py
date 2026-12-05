import pytest

from caderneta import create_app
from caderneta.db import init_db, seed_db


@pytest.fixture()
def app(tmp_path):
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "teste.sqlite")})
    with app.app_context():
        init_db()
        seed_db()
    return app


@pytest.fixture()
def client(app):
    return app.test_client()


def token(client):
    """Obtém o token CSRF da sessão (renderiza uma página para o criar)."""
    client.get("/", follow_redirects=True)
    with client.session_transaction() as s:
        return s["csrf"]


def entrar(client, email, password):
    t = token(client)
    return client.post("/login", data={"email": email, "password": password, "csrf_token": t})


def post(client, url, dados, **kw):
    dados = dict(dados)
    dados["csrf_token"] = token(client)
    return client.post(url, data=dados, **kw)


@pytest.fixture()
def coord(client):
    entrar(client, "coordenador@escola.test", "Coord#2026")
    return client


@pytest.fixture()
def direcao(client):
    entrar(client, "direcao@escola.test", "Direc#2026")
    return client
