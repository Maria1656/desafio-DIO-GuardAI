"""Exemplo intencionalmente vulnerável para estudo local. Nunca exponha em rede."""
import sqlite3


def fazer_login(conexao: sqlite3.Connection, usuario: str, senha: str):
    cursor = conexao.cursor()
    # VULNERÁVEL: dados do usuário são interpolados diretamente na query.
    query = (
        "SELECT id, username FROM usuarios "
        f"WHERE username = '{usuario}' AND password = '{senha}'"
    )
    cursor.execute(query)
    return cursor.fetchone()
