"""Validação automatizada do laboratório de SQL Injection e mitigação."""

import unittest

from app import criar_banco_memoria as criar_banco_seguro, login_seguro
from app_vulnerable import criar_banco_memoria as criar_banco_vuln, login_vulneravel


class TestLabSQLInjection(unittest.TestCase):
    """Compara o comportamento da versão vulnerável e da versão corrigida."""

    def test_versao_vulneravel_aceita_credencial_valida(self) -> None:
        conn = criar_banco_vuln()
        self.assertTrue(login_vulneravel(conn, "admin", "senha_super_segura_123"))

    def test_versao_vulneravel_permite_bypass_sqli(self) -> None:
        conn = criar_banco_vuln()
        self.assertTrue(login_vulneravel(conn, "admin' --", "qualquer_coisa"))

    def test_versao_segura_aceita_credencial_valida(self) -> None:
        conn = criar_banco_seguro()
        self.assertTrue(login_seguro(conn, "admin", "senha_super_segura_123"))

    def test_versao_segura_bloqueia_bypass_sqli(self) -> None:
        conn = criar_banco_seguro()
        self.assertFalse(login_seguro(conn, "admin' --", "qualquer_coisa"))
        self.assertFalse(login_seguro(conn, "' OR '1'='1", "' OR '1'='1"))

    def test_versao_segura_rejeita_campos_vazios(self) -> None:
        conn = criar_banco_seguro()
        self.assertFalse(login_seguro(conn, "", "senha_super_segura_123"))
        self.assertFalse(login_seguro(conn, "admin", ""))


if __name__ == "__main__":
    unittest.main()
