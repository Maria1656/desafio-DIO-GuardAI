"""Testes locais da implementação vulnerável e da versão parametrizada."""
import sqlite3
import unittest

from app import fazer_login as login_seguro
from vulnerable_app import fazer_login as login_vulneravel


class SQLInjectionTests(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        self.conexao.execute(
            "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
        )
        self.conexao.execute(
            "INSERT INTO usuarios (username, password) VALUES (?, ?)",
            ("maria", "senha-correta"),
        )
        self.conexao.commit()

    def tearDown(self):
        self.conexao.close()

    def test_login_valido(self):
        self.assertEqual(login_seguro(self.conexao, "maria", "senha-correta"), (1, "maria"))

    def test_senha_incorreta(self):
        self.assertIsNone(login_seguro(self.conexao, "maria", "errada"))

    def test_payload_nao_altera_query_parametrizada(self):
        self.assertIsNone(login_seguro(self.conexao, "' OR '1'='1' --", "qualquer"))

    def test_demo_vulneravel_no_banco_local(self):
        self.assertEqual(
            login_vulneravel(self.conexao, "' OR '1'='1' --", "qualquer"),
            (1, "maria"),
        )


if __name__ == "__main__":
    unittest.main()
