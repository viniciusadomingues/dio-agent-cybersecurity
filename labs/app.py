"""Laboratório educacional de AppSec (versão corrigida e mitigada).

Demonstra a mitigação de SQL Injection com consultas parametrizadas
e armazenamento de senhas com hash PBKDF2-HMAC-SHA256 + salt aleatório.
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[str, str]:
    """Gera salt e hash PBKDF2-HMAC-SHA256 para armazenamento seguro da senha."""
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)
    return salt.hex(), digest.hex()


def verificar_senha(senha: str, salt_hex: str, hash_hex: str) -> bool:
    """Compara a senha informada com o hash salvo em tempo constante."""
    salt = bytes.fromhex(salt_hex)
    _, novo_hash = gerar_hash_senha(senha, salt)
    return hmac.compare_digest(novo_hash, hash_hex)


def criar_banco_memoria() -> sqlite3.Connection:
    """Cria um banco SQLite em memória com usuário de teste usando hash seguro."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )
    salt_hex, hash_hex = gerar_hash_senha("senha_super_segura_123")
    cursor.execute(
        "INSERT INTO usuarios (username, salt, password_hash) VALUES (?, ?, ?)",
        ("admin", salt_hex, hash_hex),
    )
    conn.commit()
    return conn


def login_seguro(conn: sqlite3.Connection, username: str, password: str) -> bool:
    """Realiza login usando consulta SQL parametrizada e verificação por hash."""
    if not username or not password:
        return False

    cursor = conn.cursor()
    query = "SELECT salt, password_hash FROM usuarios WHERE username = ?"
    cursor.execute(query, (username,))
    registro = cursor.fetchone()

    if registro is None:
        return False

    salt_hex, hash_hex = registro
    return verificar_senha(password, salt_hex, hash_hex)


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    print("=== Laboratório de Login (Versão Segura) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")

    if login_seguro(conexao, user, pwd):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha inválidos.")
