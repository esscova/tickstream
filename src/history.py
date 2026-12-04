
"""
Módulo responsável pelo registro do histórico das cotações.
"""

from datetime import datetime
from database import conectar

def registrar_cotacao(quote):
    """Registra uma fotografia dos dados atuais de uma cotação."""

    campos = (
        "lp",
        "ch",
        "chp",
        "volume",
        "bid",
        "ask",
        "high_price",
        "low_price",
        "open_price",
        "prev_close_price",
        "description",
        "short_name",
        "type",
        "sector",
        "industry",
    )

    timestamp = datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    valores = [
        quote.symbol,
        timestamp,
        *(quote.fields.get(campo) for campo in campos),
    ]

    with conectar() as conexao:
        conexao.execute(
            """
            INSERT INTO quote_history (
                symbol,
                timestamp,
                lp,
                ch,
                chp,
                volume,
                bid,
                ask,
                high_price,
                low_price,
                open_price,
                prev_close_price,
                description,
                short_name,
                type,
                sector,
                industry
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            valores,
        )

def consultar_historico(symbol, limite=100):
    """Consulta os últimos registros históricos de um ativo."""

    campos = (
        "id",
        "symbol",
        "timestamp",
        "lp",
        "ch",
        "chp",
        "volume",
        "bid",
        "ask",
        "high_price",
        "low_price",
        "open_price",
        "prev_close_price",
    )

    colunas = ", ".join(campos)

    with conectar() as conexao:
        cursor = conexao.execute(
            f"""
            SELECT {colunas}
            FROM quote_history
            WHERE symbol = ?
            ORDER BY timestamp DESC, id DESC
            LIMIT ?
            """,
            (symbol, limite),
        )

        return cursor.fetchall()
