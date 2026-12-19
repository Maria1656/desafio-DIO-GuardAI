"""Exemplo corrigido de login com consulta parametrizada."""
import sqlite3


def fazer_login(conexao: sqlite3.Connection, usuario: str, senha: str):
    cursor = conexao.cursor()
    query = (
        "SELECT id, username FROM usuarios "
        "WHERE username = ? AND password = ?"
    )
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
