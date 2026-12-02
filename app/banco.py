"""Banco de dados (SQLite).

    Criei as tabelas do banco por aqui usando um SCRIPT SQL

    Ficaram as seguintes funções para uso no código:

    banco.consultar(sql, valores)      -> devolve uma lista de registros
    banco.consultar_um(sql, valores)   -> devolve um registro, ou None se não achar
    banco.executar(sql, valores)       -> faz INSERT, UPDATE ou DELETE

Cada registro é um dicionário(json): {"id": 1, "nome": "UFMG", "sigla": None}
"""

import os
import sqlite3
from datetime import date

# O banco é este arquivo, criado sozinho na raiz do projeto
ARQUIVO = os.getenv("FISIOTECH_DB", "fisiotech.db")

TABELAS = """
CREATE TABLE IF NOT EXISTS instituicoes (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nome   TEXT NOT NULL UNIQUE,
    sigla  TEXT
);

CREATE TABLE IF NOT EXISTS pacientes (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    nome             TEXT NOT NULL,
    cpf              TEXT,
    data_nascimento  TEXT NOT NULL,
    telefone         TEXT
);

CREATE TABLE IF NOT EXISTS aparelhos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT NOT NULL UNIQUE,
    modalidade  TEXT NOT NULL CHECK (modalidade IN ('TENS', 'NMES', 'FES')),
    manual_url  TEXT
);

CREATE TABLE IF NOT EXISTS parametros (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    nome       TEXT NOT NULL,
    simbolo    TEXT NOT NULL,
    unidade_nome TEXT,
    descricao  TEXT NOT NULL,
    faixa_min  REAL NOT NULL,
    faixa_max  REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS controles_aparelho (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    aparelho_id     INTEGER NOT NULL,
    parametro_id    INTEGER NOT NULL,
    funcao          TEXT NOT NULL,
    valor_padrao    REAL,
    descricao_texto TEXT NOT NULL,
    ordem           INTEGER NOT NULL,
    FOREIGN KEY (aparelho_id) REFERENCES aparelhos(id),
    FOREIGN KEY (parametro_id) REFERENCES parametros(id)
);

CREATE TABLE IF NOT EXISTS modulos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    numero      INTEGER NOT NULL UNIQUE,
    titulo      TEXT NOT NULL,
    modalidade  TEXT NOT NULL CHECK (modalidade IN ('TENS', 'NMES', 'FES')),
    resumo      TEXT
);
"""

# Colunas que entraram depois. Quem já tinha o arquivo do banco criado
# recebe estas colunas ao subir a API: (tabela, coluna, tipo)
COLUNAS_NOVAS = [
    ("parametros", "unidade_nome", "TEXT"),
    ("pacientes", "cpf", "TEXT"),
    ("pacientes", "telefone", "TEXT"),
]

# Datas são gravadas como texto, no formato "2000-01-31".
sqlite3.register_adapter(date, date.isoformat)

# le o aqruivo do banco e devolve uma conexao com ele
def _conectar():
    conexao = sqlite3.connect(ARQUIVO)
    conexao.row_factory = sqlite3.Row
    return conexao

# cria as tabelas do banco, caso não existam
def criar_tabelas():
    conexao = _conectar()
    try:
        conexao.executescript(TABELAS)

        # Bancos já existentes também precisam receber as colunas novas.
        for tabela, coluna, tipo in COLUNAS_NOVAS:
            existentes = {
                linha["name"]
                for linha in conexao.execute(f"PRAGMA table_info({tabela})")
            }
            if coluna not in existentes:
                conexao.execute(f"ALTER TABLE {tabela} ADD COLUMN {coluna} {tipo}")
    finally:
        conexao.close()

#  devolve uma lista de registros
def consultar(sql, valores=()):
    conexao = _conectar()
    try:
        return [dict(linha) for linha in conexao.execute(sql, valores).fetchall()]
    finally:
        conexao.close()

#  devolve um registro, ou None se não achar
def consultar_um(sql, valores=()):
    registros = consultar(sql, valores)
    return registros[0] if registros else None

# faz INSERT, UPDATE ou DELETE
def executar(sql, valores=()):
    """Devolve o id do registro criado (útil depois de um INSERT)."""
    conexao = _conectar()
    try:
        cursor = conexao.execute(sql, valores)
        conexao.commit()
        return cursor.lastrowid
    finally:
        conexao.close()
