
"""
Módulo responsável pelo gerenciamento do banco de dados.
"""

import sqlite3
from pathlib import Path
from contextlib import contextmanager

# raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# path bd
DB_DIR = BASE_DIR / "data"
DB_PATH = DB_DIR / "tickstream.db"

@contextmanager
def conectar():
    """Gerencia a conexão e as transações com o banco de dados."""

    DB_DIR.mkdir(parents=True, exist_ok=True)

    conexao = sqlite3.connect(DB_PATH)

    try:
        with conexao:
            yield conexao
    finally:
        conexao.close()

def inicializar_banco():
    """Cria a estrutura inicial do banco de dados."""

    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS quote_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                timestamp TEXT NOT NULL,

                lp REAL,
                ch REAL,
                chp REAL,
                volume REAL,

                bid REAL,
                ask REAL,

                high_price REAL,
                low_price REAL,
                open_price REAL,
                prev_close_price REAL,

                description TEXT,
                short_name TEXT,
                type TEXT,
                sector TEXT,
                industry TEXT
            )
        """)

        conexao.execute("""
            CREATE INDEX IF NOT EXISTS idx_quote_history_symbol_timestamp
            ON quote_history (symbol, timestamp)
        """)
