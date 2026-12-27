"""Acesso ao banco de dados: tabelas, cadastros e buscas."""

import sqlite3
from datetime import date

from placar import vencedor_do_placar

PISOS = ("saibro", "rápida", "grama")
MAOS = ("destro", "canhoto")

TABELAS = """
CREATE TABLE IF NOT EXISTS jogadores (
    id   INTEGER PRIMARY KEY,
    nome TEXT NOT NULL UNIQUE COLLATE NOCASE,
    mao  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS partidas (
    id          INTEGER PRIMARY KEY,
    data        TEXT NOT NULL,
    piso        TEXT NOT NULL,
    placar      TEXT NOT NULL,
    jogador1_id INTEGER NOT NULL REFERENCES jogadores(id),
    jogador2_id INTEGER NOT NULL REFERENCES jogadores(id),
    vencedor_id INTEGER NOT NULL REFERENCES jogadores(id),
    CHECK (jogador1_id <> jogador2_id),
    CHECK (vencedor_id IN (jogador1_id, jogador2_id))
);
"""


def conectar(caminho="tenis.db"):
    """Abre o banco e cria as tabelas, se ainda não existirem."""
    conexao = sqlite3.connect(caminho)
    conexao.row_factory = sqlite3.Row
    # O SQLite só confere as chaves estrangeiras quando isto está ligado.
    conexao.execute("PRAGMA foreign_keys = ON")
    conexao.executescript(TABELAS)
    return conexao


def cadastrar_jogador(conexao, nome, mao):
    """Cadastra um jogador e devolve o id dele."""
    nome = nome.strip()
    if not nome:
        raise ValueError("O nome não pode ficar vazio.")
    if mao not in MAOS:
        raise ValueError(f"A mão deve ser uma destas: {', '.join(MAOS)}.")

    try:
        with conexao:
            cursor = conexao.execute(
                "INSERT INTO jogadores (nome, mao) VALUES (?, ?)", (nome, mao)
            )
    except sqlite3.IntegrityError:
        raise ValueError(f"Já existe um jogador chamado {nome}.") from None
    return cursor.lastrowid


def listar_jogadores(conexao):
    return conexao.execute(
        "SELECT id, nome, mao FROM jogadores ORDER BY nome"
    ).fetchall()


def buscar_jogador(conexao, jogador_id):
    jogador = conexao.execute(
        "SELECT id, nome, mao FROM jogadores WHERE id = ?", (jogador_id,)
    ).fetchone()
    if jogador is None:
        raise ValueError(f"Não existe jogador com o id {jogador_id}.")
    return jogador


def registrar_partida(conexao, data, piso, placar, jogador1_id, jogador2_id):
    """Registra uma partida e devolve o id dela.

    O placar é escrito do ponto de vista do jogador 1, como "6/4 3/6 7/5".
    O vencedor é descoberto pelo placar.
    """
    try:
        data = date.fromisoformat(data).isoformat()
    except ValueError:
        raise ValueError("A data deve estar no formato AAAA-MM-DD.") from None
    if piso not in PISOS:
        raise ValueError(f"O piso deve ser um destes: {', '.join(PISOS)}.")
    if jogador1_id == jogador2_id:
        raise ValueError("Os dois jogadores precisam ser diferentes.")

    buscar_jogador(conexao, jogador1_id)
    buscar_jogador(conexao, jogador2_id)
    vencedor_id = jogador1_id if vencedor_do_placar(placar) == 1 else jogador2_id

    with conexao:
        cursor = conexao.execute(
            """
            INSERT INTO partidas
                (data, piso, placar, jogador1_id, jogador2_id, vencedor_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (data, piso, placar.strip(), jogador1_id, jogador2_id, vencedor_id),
        )
    return cursor.lastrowid
