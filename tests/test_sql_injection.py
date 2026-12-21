import tempfile
import unittest
from pathlib import Path

from agent import app, app_secure

PAYLOAD_LOCAL = "' OR '1'='1' --"
SENHA_LAB = "SenhaFicticia-Lab-2026"


class TesteSqlInjectionEmLaboratorio(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        base = Path(self.temp.name)
        self.db_vulneravel = base / "vulneravel.db"
        self.db_seguro = base / "seguro.db"
        app.preparar_banco(self.db_vulneravel)
        app_secure.preparar_banco(self.db_seguro)

    def tearDown(self):
        self.temp.cleanup()

    def test_login_legitimo_na_versao_vulneravel(self):
        self.assertEqual(
            app.fazer_login("admin_lab", SENHA_LAB, self.db_vulneravel),
            "Acesso Permitido!",
        )

    def test_entrada_altera_consulta_na_versao_vulneravel(self):
        # Prova controlada apenas no SQLite temporário criado pelo teste.
        self.assertEqual(
            app.fazer_login(PAYLOAD_LOCAL, "qualquer", self.db_vulneravel),
            "Acesso Permitido!",
        )

    def test_login_legitimo_na_versao_corrigida(self):
        self.assertEqual(
            app_secure.fazer_login("admin_lab", SENHA_LAB, self.db_seguro),
            "Acesso Permitido!",
        )

    def test_senha_errada_e_negada_na_versao_corrigida(self):
        self.assertEqual(
            app_secure.fazer_login("admin_lab", "incorreta", self.db_seguro),
            "Acesso Negado.",
        )

    def test_entrada_sql_no_usuario_e_tratada_como_dado(self):
        self.assertEqual(
            app_secure.fazer_login(PAYLOAD_LOCAL, "qualquer", self.db_seguro),
            "Acesso Negado.",
        )

    def test_entrada_sql_na_senha_e_tratada_como_dado(self):
        self.assertEqual(
            app_secure.fazer_login("admin_lab", PAYLOAD_LOCAL, self.db_seguro),
            "Acesso Negado.",
        )

    def test_usuario_inexistente_e_negado(self):
        self.assertEqual(
            app_secure.fazer_login("nao-existe", "qualquer", self.db_seguro),
            "Acesso Negado.",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
