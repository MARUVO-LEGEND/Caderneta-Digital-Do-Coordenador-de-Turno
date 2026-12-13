PRAGMA foreign_keys = OFF;
DROP TABLE IF EXISTS reuniao_aluno;
DROP TABLE IF EXISTS reuniao_encarregado;
DROP TABLE IF EXISTS reuniao;
DROP TABLE IF EXISTS contacto;
DROP TABLE IF EXISTS aluno_encarregado;
DROP TABLE IF EXISTS encarregado;
DROP TABLE IF EXISTS medida;
DROP TABLE IF EXISTS ocorrencia_pessoa;
DROP TABLE IF EXISTS ocorrencia_aluno;
DROP TABLE IF EXISTS ocorrencia;
DROP TABLE IF EXISTS aluno;
DROP TABLE IF EXISTS turma;
DROP TABLE IF EXISTS utilizador;
PRAGMA foreign_keys = ON;

CREATE TABLE utilizador (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    perfil TEXT NOT NULL CHECK (perfil IN ('admin', 'coordenador', 'direcao'))
);

CREATE TABLE turma (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    turno TEXT NOT NULL CHECK (turno IN ('Manhã', 'Tarde', 'Noite')),
    curso TEXT NOT NULL,
    classe TEXT NOT NULL,
    UNIQUE (nome, turno, curso, classe)
);

CREATE TABLE aluno (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    turma_id INTEGER NOT NULL REFERENCES turma (id)
);

CREATE TABLE ocorrencia (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    hora TEXT,
    local TEXT,
    tipo TEXT NOT NULL,
    descricao TEXT NOT NULL,
    registado_por INTEGER NOT NULL REFERENCES utilizador (id),
    criado_em TEXT NOT NULL DEFAULT (datetime('now'))
);

-- Vários alunos por ocorrência (envolvidos ou testemunhas)
CREATE TABLE ocorrencia_aluno (
    ocorrencia_id INTEGER NOT NULL REFERENCES ocorrencia (id) ON DELETE CASCADE,
    aluno_id INTEGER NOT NULL REFERENCES aluno (id),
    papel TEXT NOT NULL CHECK (papel IN ('envolvido', 'testemunha')),
    PRIMARY KEY (ocorrencia_id, aluno_id)
);

-- Pessoas que não são alunos (professores, funcionários, etc.)
CREATE TABLE ocorrencia_pessoa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ocorrencia_id INTEGER NOT NULL REFERENCES ocorrencia (id) ON DELETE CASCADE,
    nome TEXT NOT NULL,
    funcao TEXT,
    tipo TEXT NOT NULL CHECK (tipo IN ('testemunha', 'interveniente'))
);

CREATE TABLE medida (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ocorrencia_id INTEGER NOT NULL REFERENCES ocorrencia (id) ON DELETE CASCADE,
    aluno_id INTEGER NOT NULL REFERENCES aluno (id),
    tipo TEXT NOT NULL,
    descricao TEXT NOT NULL,
    data_decisao TEXT NOT NULL,
    prazo TEXT,
    estado TEXT NOT NULL DEFAULT 'por_cumprir'
        CHECK (estado IN ('por_cumprir', 'em_cumprimento', 'cumprida')),
    data_cumprimento TEXT,
    registado_por INTEGER NOT NULL REFERENCES utilizador (id),
    criado_em TEXT NOT NULL DEFAULT (datetime('now'))
);

-- Sprint 4: encarregados de educação, contactos e reuniões
CREATE TABLE encarregado (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    email TEXT
);

-- Um encarregado pode ter vários educandos e um aluno pode ter mais de um encarregado (RN13)
CREATE TABLE aluno_encarregado (
    aluno_id INTEGER NOT NULL REFERENCES aluno (id),
    encarregado_id INTEGER NOT NULL REFERENCES encarregado (id) ON DELETE CASCADE,
    parentesco TEXT,
    PRIMARY KEY (aluno_id, encarregado_id)
);

CREATE TABLE contacto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    aluno_id INTEGER NOT NULL REFERENCES aluno (id),
    encarregado_id INTEGER NOT NULL REFERENCES encarregado (id),
    data TEXT NOT NULL,
    meio TEXT NOT NULL,
    resumo TEXT NOT NULL,
    registado_por INTEGER NOT NULL REFERENCES utilizador (id),
    criado_em TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE reuniao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    hora TEXT NOT NULL,
    local TEXT,
    motivo TEXT NOT NULL,
    estado TEXT NOT NULL DEFAULT 'agendada' CHECK (estado IN ('agendada', 'realizada', 'cancelada')),
    registado_por INTEGER NOT NULL REFERENCES utilizador (id),
    criado_em TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE reuniao_encarregado (
    reuniao_id INTEGER NOT NULL REFERENCES reuniao (id) ON DELETE CASCADE,
    encarregado_id INTEGER NOT NULL REFERENCES encarregado (id),
    PRIMARY KEY (reuniao_id, encarregado_id)
);

CREATE TABLE reuniao_aluno (
    reuniao_id INTEGER NOT NULL REFERENCES reuniao (id) ON DELETE CASCADE,
    aluno_id INTEGER NOT NULL REFERENCES aluno (id),
    PRIMARY KEY (reuniao_id, aluno_id)
);

CREATE INDEX idx_ae_encarregado ON aluno_encarregado (encarregado_id);
CREATE INDEX idx_contacto_aluno ON contacto (aluno_id);
CREATE INDEX idx_reuniao_data ON reuniao (data);
CREATE INDEX idx_aluno_turma ON aluno (turma_id);
CREATE INDEX idx_oa_aluno ON ocorrencia_aluno (aluno_id);
CREATE INDEX idx_medida_aluno ON medida (aluno_id);
CREATE INDEX idx_medida_ocorrencia ON medida (ocorrencia_id);
