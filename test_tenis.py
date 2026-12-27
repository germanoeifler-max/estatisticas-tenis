"""Testes automáticos. Para rodar: python -m unittest"""

import unittest

import banco
import estatisticas
from placar import vencedor_do_placar


class TestPlacar(unittest.TestCase):
    def test_descobre_o_vencedor(self):
        self.assertEqual(vencedor_do_placar("6/4 6/3"), 1)
        self.assertEqual(vencedor_do_placar("6/4 3/6 6/7"), 2)

    def test_recusa_placares_invalidos(self):
        invalidos = ["", "abc", "6/5 6/4", "8/6 6/4", "6/-1 6/0",
                     "6/4", "6/4 3/6", "6/4 6/3 6/2"]
        for placar in invalidos:
            with self.subTest(placar=placar):
                with self.assertRaises(ValueError):
                    vencedor_do_placar(placar)


class TestBanco(unittest.TestCase):
    def setUp(self):
        # Cada teste usa um banco novo, que só existe na memória.
        self.conexao = banco.conectar(":memory:")
        self.ana = banco.cadastrar_jogador(self.conexao, "Ana", "destro")
        self.bruno = banco.cadastrar_jogador(self.conexao, "Bruno", "canhoto")
        self.carla = banco.cadastrar_jogador(self.conexao, "Carla", "destro")

    def tearDown(self):
        self.conexao.close()

    def registrar(self, piso, placar, jogador1, jogador2, data="2026-12-01"):
        return banco.registrar_partida(
            self.conexao, data, piso, placar, jogador1, jogador2
        )

    def test_recusa_nome_repetido(self):
        with self.assertRaises(ValueError):
            banco.cadastrar_jogador(self.conexao, "ana", "destro")

    def test_recusa_partida_invalida(self):
        with self.assertRaises(ValueError):
            self.registrar("saibro", "6/4 6/4", self.ana, self.ana)
        with self.assertRaises(ValueError):
            self.registrar("saibro", "6/4 6/4", self.ana, 999)
        with self.assertRaises(ValueError):
            self.registrar("areia", "6/4 6/4", self.ana, self.bruno)
        with self.assertRaises(ValueError):
            self.registrar("saibro", "6/4 6/4", self.ana, self.bruno, "01/12/2026")

    def test_desempenho_por_piso(self):
        self.registrar("saibro", "6/4 6/4", self.ana, self.bruno)
        self.registrar("saibro", "6/4 6/4", self.bruno, self.ana)
        self.registrar("saibro", "4/6 4/6", self.carla, self.ana)
        self.registrar("grama", "6/4 6/4", self.carla, self.ana)

        linhas = estatisticas.desempenho_por_piso(self.conexao, self.ana)

        self.assertEqual(
            [tuple(linha) for linha in linhas],
            [("saibro", 3, 2, 1, 66.7), ("grama", 1, 0, 1, 0.0)],
        )

    def test_confronto_direto_ignora_outros_jogadores(self):
        self.registrar("saibro", "6/4 6/4", self.ana, self.bruno, "2026-11-01")
        self.registrar("grama", "6/4 6/4", self.bruno, self.ana, "2026-12-01")
        self.registrar("grama", "6/4 6/4", self.carla, self.ana)

        partidas = estatisticas.confronto_direto(
            self.conexao, self.ana, self.bruno
        )

        self.assertEqual([p["vencedor"] for p in partidas], ["Bruno", "Ana"])


if __name__ == "__main__":
    unittest.main()
