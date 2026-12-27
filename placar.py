"""Regras do placar em melhor de 3 sets."""


def set_valido(games1, games2):
    """Diz se um set terminou com um resultado possível, como 6/4 ou 7/6."""
    maior = max(games1, games2)
    menor = min(games1, games2)
    if maior == 6:
        return 0 <= menor <= 4
    return maior == 7 and menor in (5, 6)


def vencedor_do_placar(placar):
    """Devolve 1 ou 2, conforme o jogador que venceu a partida."""
    sets1 = 0
    sets2 = 0

    for texto in placar.split():
        if sets1 == 2 or sets2 == 2:
            raise ValueError("Há sets depois do fim da partida.")

        try:
            games1, games2 = (int(numero) for numero in texto.split("/"))
        except ValueError:
            raise ValueError("Escreva o placar assim: 6/4 3/6 7/5.") from None
        if not set_valido(games1, games2):
            raise ValueError(f"O set {texto} não é um resultado válido.")

        if games1 > games2:
            sets1 += 1
        else:
            sets2 += 1

    if sets1 == 2:
        return 1
    if sets2 == 2:
        return 2
    raise ValueError("O placar está incompleto: alguém precisa vencer 2 sets.")
