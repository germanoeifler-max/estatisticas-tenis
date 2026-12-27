"""Menu do programa no terminal."""

import sys

import banco
import estatisticas

MENU = """
=== Estatísticas de Tênis ===
1. Cadastrar jogador
2. Registrar partida
3. Desempenho por piso
4. Confronto direto
0. Sair"""


def ler_id(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        raise ValueError("Digite o número do jogador.") from None


def mostrar_jogadores(conexao):
    jogadores = banco.listar_jogadores(conexao)
    if not jogadores:
        raise ValueError("Cadastre um jogador primeiro.")
    for jogador in jogadores:
        print(f"  {jogador['id']}. {jogador['nome']} ({jogador['mao']})")


def cadastrar_jogador(conexao):
    nome = input("Nome: ")
    mao = input(f"Mão ({'/'.join(banco.MAOS)}): ").strip().lower()
    banco.cadastrar_jogador(conexao, nome, mao)
    print("Jogador cadastrado.")


def registrar_partida(conexao):
    mostrar_jogadores(conexao)
    jogador1 = ler_id("Número do jogador 1: ")
    jogador2 = ler_id("Número do jogador 2: ")
    data = input("Data (AAAA-MM-DD): ").strip()
    piso = input(f"Piso ({'/'.join(banco.PISOS)}): ").strip().lower()
    placar = input("Placar do jogador 1 (ex.: 6/4 3/6 7/5): ")
    banco.registrar_partida(conexao, data, piso, placar, jogador1, jogador2)
    print("Partida registrada.")


def mostrar_desempenho(conexao):
    mostrar_jogadores(conexao)
    jogador = banco.buscar_jogador(conexao, ler_id("Número do jogador: "))
    linhas = estatisticas.desempenho_por_piso(conexao, jogador["id"])
    if not linhas:
        print(f"{jogador['nome']} ainda não tem partidas.")
        return

    print(f"\n{jogador['nome']}")
    print(f"{'Piso':<8} {'Jogos':>5} {'Vit.':>5} {'Der.':>5} {'Aprov.':>7}")
    for linha in linhas:
        print(
            f"{linha['piso']:<8} {linha['jogos']:>5} {linha['vitorias']:>5} "
            f"{linha['derrotas']:>5} {linha['aproveitamento']:>6}%"
        )


def mostrar_confronto(conexao):
    mostrar_jogadores(conexao)
    a = banco.buscar_jogador(conexao, ler_id("Número do primeiro jogador: "))
    b = banco.buscar_jogador(conexao, ler_id("Número do segundo jogador: "))
    if a["id"] == b["id"]:
        raise ValueError("Os dois jogadores precisam ser diferentes.")
    partidas = estatisticas.confronto_direto(conexao, a["id"], b["id"])
    if not partidas:
        print("Eles ainda não se enfrentaram.")
        return

    vitorias_a = sum(1 for p in partidas if p["vencedor_id"] == a["id"])
    vitorias_b = len(partidas) - vitorias_a
    print(f"\n{a['nome']} {vitorias_a} x {vitorias_b} {b['nome']}")
    for p in partidas:
        print(
            f"{p['data']}  {p['piso']:<7} {p['jogador1']} x {p['jogador2']}: "
            f"{p['placar']} (venceu {p['vencedor']})"
        )


OPCOES = {
    "1": cadastrar_jogador,
    "2": registrar_partida,
    "3": mostrar_desempenho,
    "4": mostrar_confronto,
}


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else "tenis.db"
    conexao = banco.conectar(caminho)
    try:
        while True:
            print(MENU)
            opcao = input("Opção: ").strip()
            if opcao == "0":
                break
            if opcao not in OPCOES:
                print("Opção inválida.")
                continue
            try:
                OPCOES[opcao](conexao)
            except ValueError as erro:
                print(f"Erro: {erro}")
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
