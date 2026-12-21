"""Versão corrigida para demonstração local.

Usa consulta parametrizada e PBKDF2-HMAC-SHA256 com salt aleatório por usuário.
"""

import hashlib
import hmac
import os
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("banco_de_dados_seguro.db")
ITERACOES_PBKDF2 = 600_000
ALGORITMO = "sha256"
SALT_DUMMY = bytes(16)
HASH_DUMMY = hashlib.pbkdf2_hmac(
    ALGORITMO, b"senha-dummy-nao-utilizavel", SALT_DUMMY, ITERACOES_PBKDF2
)


def _hash_senha(senha: str, salt: bytes | None = None) -> tuple[str, str]:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        ALGORITMO, senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return digest.hex(), salt.hex()


def _conferir_senha(senha: str, hash_hex: str, salt_hex: str) -> bool:
    try:
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_hex)
    except (TypeError, ValueError):
        return False

    calculado = hashlib.pbkdf2_hmac(
        ALGORITMO, senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return hmac.compare_digest(calculado, esperado)


def criar_usuario(conexao: sqlite3.Connection, username: str, senha: str) -> None:
    hash_hex, salt_hex = _hash_senha(senha)
    conexao.execute(
        "INSERT INTO usuarios (username, password_hash, password_salt) "
        "VALUES (?, ?, ?)",
        (username, hash_hex, salt_hex),
    )


def preparar_banco(db_path: Path = DB_PATH) -> None:
    """Cria um banco local de demonstração e uma conta fictícia."""
    with sqlite3.connect(db_path) as conexao:
        conexao.execute(
            "CREATE TABLE IF NOT EXISTS usuarios ("
            "username TEXT PRIMARY KEY, password_hash TEXT NOT NULL, "
            "password_salt TEXT NOT NULL)"
        )
        existe = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ?", ("admin_lab",)
        ).fetchone()
        if existe is None:
            criar_usuario(conexao, "admin_lab", "SenhaFicticia-Lab-2026")


def fazer_login(usuario: str, senha: str, db_path: Path = DB_PATH) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    with sqlite3.connect(db_path) as conexao:
        cursor = conexao.cursor()
        # SEGURO: a estrutura SQL é fixa e o valor é vinculado separadamente.
        cursor.execute(
            "SELECT password_hash, password_salt FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()

    if linha is None:
        # Mantém um cálculo de hash também para usuário inexistente.
        hash_hex, salt_hex = HASH_DUMMY.hex(), SALT_DUMMY.hex()
        usuario_existe = False
    else:
        hash_hex, salt_hex = linha
        usuario_existe = True

    senha_valida = _conferir_senha(senha, hash_hex, salt_hex)
    if usuario_existe and senha_valida:
        return "Acesso Permitido!"
    return "Acesso Negado."


if __name__ == "__main__":
    preparar_banco()
    print("Laboratório local — versão corrigida.")
    usuario = input("Usuário fictício: ")
    senha = input("Senha fictícia: ")
    print(fazer_login(usuario, senha))
