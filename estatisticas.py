"""Consultas SQL que calculam as estatísticas."""


def desempenho_por_piso(conexao, jogador_id):
    """Jogos, vitórias, derrotas e aproveitamento do jogador em cada piso."""
    return conexao.execute(
        """
        SELECT piso,
               COUNT(*) AS jogos,
               SUM(CASE WHEN vencedor_id = :id THEN 1 ELSE 0 END) AS vitorias,
               SUM(CASE WHEN vencedor_id <> :id THEN 1 ELSE 0 END) AS derrotas,
               ROUND(100.0 * SUM(CASE WHEN vencedor_id = :id THEN 1 ELSE 0 END)
                     / COUNT(*), 1) AS aproveitamento
          FROM partidas
         WHERE :id IN (jogador1_id, jogador2_id)
         GROUP BY piso
         ORDER BY aproveitamento DESC, piso
        """,
        {"id": jogador_id},
    ).fetchall()


def confronto_direto(conexao, id_a, id_b):
    """Partidas entre dois jogadores, da mais recente para a mais antiga."""
    return conexao.execute(
        """
        SELECT p.data,
               p.piso,
               p.placar,
               j1.nome AS jogador1,
               j2.nome AS jogador2,
               p.vencedor_id,
               v.nome AS vencedor
          FROM partidas AS p
          JOIN jogadores AS j1 ON j1.id = p.jogador1_id
          JOIN jogadores AS j2 ON j2.id = p.jogador2_id
          JOIN jogadores AS v  ON v.id  = p.vencedor_id
         WHERE (p.jogador1_id = :a AND p.jogador2_id = :b)
            OR (p.jogador1_id = :b AND p.jogador2_id = :a)
         ORDER BY p.data DESC, p.id DESC
        """,
        {"a": id_a, "b": id_b},
    ).fetchall()
