"""Versão intencionalmente vulnerável para demonstração local de SQL Injection.

Use somente com o banco descartável criado por setup_lab.py.
Não exponha esta função em uma aplicação ou servidor público.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("banco_de_dados_vulneravel.db")


def preparar_banco(db_path: Path = DB_PATH) -> None:
    """Cria um banco local de demonstração com uma conta totalmente fictícia."""
    with sqlite3.connect(db_path) as conexao:
        conexao.execute(
            "CREATE TABLE IF NOT EXISTS usuarios "
            "(username TEXT PRIMARY KEY, password TEXT NOT NULL)"
        )
        conexao.execute(
            "INSERT OR IGNORE INTO usuarios (username, password) VALUES (?, ?)",
            ("admin_lab", "SenhaFicticia-Lab-2026"),
        )


def fazer_login(usuario: str, senha: str, db_path: Path = DB_PATH) -> str:
    """Login inseguro: concatena dados na instrução SQL (apenas para estudo)."""
    with sqlite3.connect(db_path) as conexao:
        cursor = conexao.cursor()
        # VULNERÁVEL: valores controlados pelo usuário alteram a sintaxe da consulta.
        query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
        cursor.execute(query)
        resultado = cursor.fetchall()

    return "Acesso Permitido!" if resultado else "Acesso Negado."


if __name__ == "__main__":
    preparar_banco()
    print("Laboratório local — versão vulnerável (não usar em produção).")
    usuario = input("Usuário fictício: ")
    senha = input("Senha fictícia: ")
    print(fazer_login(usuario, senha))
