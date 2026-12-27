"""Cria o banco exemplo.db com jogadores e partidas fictícios."""

from pathlib import Path

import banco

ARQUIVO = "exemplo.db"


def criar_exemplo(caminho=ARQUIVO):
    Path(caminho).unlink(missing_ok=True)
    conexao = banco.conectar(caminho)

    ana = banco.cadastrar_jogador(conexao, "Ana", "destro")
    bruno = banco.cadastrar_jogador(conexao, "Bruno", "canhoto")
    carla = banco.cadastrar_jogador(conexao, "Carla", "destro")

    partidas = [
        ("2026-10-03", "saibro", "6/4 6/3", ana, bruno),
        ("2026-10-17", "rápida", "6/7 4/6", ana, bruno),
        ("2026-11-07", "saibro", "3/6 7/5 4/6", bruno, ana),
        ("2026-11-14", "saibro", "6/2 3/6 6/4", carla, ana),
        ("2026-11-28", "rápida", "7/6 6/4", ana, carla),
        ("2026-12-05", "grama", "6/1 6/2", bruno, carla),
    ]
    for partida in partidas:
        banco.registrar_partida(conexao, *partida)
    conexao.close()


if __name__ == "__main__":
    criar_exemplo()
    print(f"Pronto. Agora rode: python main.py {ARQUIVO}")
