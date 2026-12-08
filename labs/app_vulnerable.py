"""Laboratório educacional de AppSec (versão vulnerável).

ATENÇÃO: Código propositalmente vulnerável a SQL Injection para fins
exclusivamente didáticos em ambiente local isolado.
Use apenas para praticar análise de vulnerabilidades e validação de correções.
"""

import sqlite3


def criar_banco_memoria() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com um usuário de teste."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES (?, ?)",
        ("admin", "senha_super_segura_123"),
    )
    conn.commit()
    return conn


def login_vulneravel(conn: sqlite3.Connection, username: str, password: str) -> bool:
    """Realiza login concatenando entradas diretamente na query SQL (VULNERÁVEL)."""
    cursor = conn.cursor()
    query = (
        "SELECT id, username FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    usuario = cursor.fetchone()
    return usuario is not None


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    print("=== Laboratório de Login (Versão Vulnerável) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")

    if login_vulneravel(conexao, user, pwd):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha inválidos.")
