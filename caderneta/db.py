"""Acesso à base de dados SQLite e comandos de inicialização."""
import sqlite3

import click
from flask import current_app, g
from werkzeug.security import generate_password_hash


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_erro=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    with current_app.open_resource("schema.sql") as f:
        db.executescript(f.read().decode("utf-8"))


def seed_db():
    """Dados FICTÍCIOS para testes e demonstração (Lei n.º 22/11)."""
    db = get_db()
    utilizadores = [
        ("Administrador Demo", "admin@escola.test", "Admin#2026", "admin"),
        ("Coordenador Demo", "coordenador@escola.test", "Coord#2026", "coordenador"),
        ("Direcção Demo", "direcao@escola.test", "Direc#2026", "direcao"),
    ]
    for nome, email, pw, perfil in utilizadores:
        db.execute(
            "INSERT INTO utilizador (nome, email, password_hash, perfil) VALUES (?, ?, ?, ?)",
            (nome, email, generate_password_hash(pw), perfil),
        )
    turmas = [
        ("IG10A", "Manhã", "Informática de Gestão", "10.ª"),
        ("EL11B", "Tarde", "Electricidade", "11.ª"),
        ("MC12A", "Manhã", "Mecânica", "12.ª"),
    ]
    for t in turmas:
        db.execute("INSERT INTO turma (nome, turno, curso, classe) VALUES (?, ?, ?, ?)", t)
    alunos = [
        ("1001", "Teresa Domingos", 1), ("1002", "Paulo Sebastião", 1),
        ("1003", "Ana Kiala", 1), ("1004", "Manuel Capita", 1),
        ("2001", "Joana Mateus", 2), ("2002", "Pedro Luvualu", 2),
        ("2003", "Sofia Quimbamba", 2), ("2004", "Carlos Ndombele", 2),
        ("3001", "Isabel Cassoma", 3), ("3002", "Rui Fernandes", 3),
        ("3003", "Luísa Tchipilica", 3), ("3004", "Mário Kapapelo", 3),
    ]
    for a in alunos:
        db.execute("INSERT INTO aluno (numero, nome, turma_id) VALUES (?, ?, ?)", a)

    # Ocorrência de demonstração, com o cenário do enunciado (três alunos de turmas diferentes)
    db.execute(
        "INSERT INTO ocorrencia (data, hora, local, tipo, descricao, registado_por) "
        "VALUES ('2026-12-02', '10:15', 'Pátio', 'Indisciplina', "
        "'Discussão durante o intervalo entre três alunos de turmas diferentes, com troca de empurrões.', 2)"
    )
    for aluno_id, papel in [(1, "envolvido"), (5, "envolvido"), (9, "envolvido"), (2, "testemunha")]:
        db.execute(
            "INSERT INTO ocorrencia_aluno (ocorrencia_id, aluno_id, papel) VALUES (1, ?, ?)",
            (aluno_id, papel),
        )
    db.execute(
        "INSERT INTO ocorrencia_pessoa (ocorrencia_id, nome, funcao, tipo) "
        "VALUES (1, 'Prof. Demo Silva', 'Professor', 'testemunha')"
    )
    db.execute(
        "INSERT INTO ocorrencia_pessoa (ocorrencia_id, nome, funcao, tipo) "
        "VALUES (1, 'Funcionário Demo Costa', 'Funcionário', 'testemunha')"
    )
    db.execute(
        "INSERT INTO medida (ocorrencia_id, aluno_id, tipo, descricao, data_decisao, prazo, estado, registado_por) "
        "VALUES (1, 1, 'Advertência escrita', 'Advertência escrita comunicada ao encarregado de educação.', "
        "'2026-12-03', '2026-12-10', 'em_cumprimento', 2)"
    )
    # Sprint 4: encarregados, contactos e reunião de demonstração (telefones fictícios)
    db.execute("INSERT INTO encarregado (nome, telefone, email) VALUES ('Encarregado Demo Domingos', '900000001', NULL)")
    db.execute("INSERT INTO encarregado (nome, telefone, email) VALUES ('Encarregada Demo Mateus', '900000002', 'demo@escola.test')")
    db.execute("INSERT INTO aluno_encarregado (aluno_id, encarregado_id, parentesco) VALUES (1, 1, 'Pai')")
    db.execute("INSERT INTO aluno_encarregado (aluno_id, encarregado_id, parentesco) VALUES (5, 2, 'Mãe')")
    db.execute(
        "INSERT INTO contacto (aluno_id, encarregado_id, data, meio, resumo, registado_por) "
        "VALUES (1, 1, '2026-12-03', 'Telefone', 'Informado da advertência escrita aplicada ao educando.', 2)"
    )
    db.execute(
        "INSERT INTO reuniao (data, hora, local, motivo, registado_por) "
        "VALUES ('2026-12-09', '14:30', 'Gabinete da coordenação', 'Acompanhamento da medida aplicada.', 2)"
    )
    db.execute("INSERT INTO reuniao_encarregado (reuniao_id, encarregado_id) VALUES (1, 1)")
    db.execute("INSERT INTO reuniao_aluno (reuniao_id, aluno_id) VALUES (1, 1)")
    db.commit()


@click.command("init-db")
def init_db_command():
    """Cria as tabelas (apaga os dados existentes)."""
    init_db()
    click.echo("Base de dados criada.")


@click.command("seed-db")
def seed_db_command():
    """Insere dados fictícios de demonstração."""
    seed_db()
    click.echo("Dados fictícios inseridos.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
    app.cli.add_command(seed_db_command)
