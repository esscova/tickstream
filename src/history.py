
"""
Módulo responsável pelo registro do histórico das cotações.
"""

from datetime import datetime
from src.database import conectar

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

def consultar_historico_periodo(symbol, inicio, fim):
    """Consulta o histórico de um ativo dentro de um intervalo."""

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
              AND timestamp >= ?
              AND timestamp <= ?
            ORDER BY timestamp ASC, id ASC
            """,
            (symbol, inicio, fim),
        )

        return cursor.fetchall()

def resumir_historico(symbol, inicio, fim):
    """Retorna indicadores estatísticos de um ativo em determinado período."""

    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT
                COUNT(*) AS total_registros,
                MIN(lp) AS menor_preco,
                MAX(lp) AS maior_preco,

                (
                    SELECT lp
                    FROM quote_history
                    WHERE symbol = ?
                      AND timestamp >= ?
                      AND timestamp <= ?
                      AND lp IS NOT NULL
                    ORDER BY timestamp ASC, id ASC
                    LIMIT 1
                ) AS primeiro_preco,

                (
                    SELECT lp
                    FROM quote_history
                    WHERE symbol = ?
                      AND timestamp >= ?
                      AND timestamp <= ?
                      AND lp IS NOT NULL
                    ORDER BY timestamp DESC, id DESC
                    LIMIT 1
                ) AS ultimo_preco,

                MIN(volume) AS menor_volume,
                MAX(volume) AS maior_volume

            FROM quote_history
            WHERE symbol = ?
              AND timestamp >= ?
              AND timestamp <= ?
            """,
            (
                symbol, inicio, fim,
                symbol, inicio, fim,
                symbol, inicio, fim,
            ),
        )

        resultado = cursor.fetchone()

    resumo = {
        "total_registros": resultado[0],
        "menor_preco": resultado[1],
        "maior_preco": resultado[2],
        "primeiro_preco": resultado[3],
        "ultimo_preco": resultado[4],
        "menor_volume": resultado[5],
        "maior_volume": resultado[6],
    }

    primeiro = resumo["primeiro_preco"]
    ultimo = resumo["ultimo_preco"]

    if primeiro is not None and primeiro != 0 and ultimo is not None:
        resumo["variacao_percentual"] = (
            (ultimo - primeiro) / primeiro
        ) * 100
    else:
        resumo["variacao_percentual"] = None

    return resumo

def consultar_ativos():
    """Consulta os ativos registrados no histórico."""

    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT
                symbol,
                COUNT(*) AS total_registros,
                MAX(timestamp) AS ultima_atualizacao
            FROM quote_history
            GROUP BY symbol
            ORDER BY symbol
            """
        )

        return cursor.fetchall()

def consultar_ultimas_cotacoes():
    """Consulta a cotação mais recente de cada ativo."""

    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT
                q.symbol,
                q.lp,
                q.chp,
                q.volume,
                q.timestamp
            FROM quote_history AS q
            INNER JOIN (
                SELECT
                    symbol,
                    MAX(id) AS ultimo_id --mais recente
                FROM quote_history
                GROUP BY symbol
            ) AS ultimas
                ON q.id = ultimas.ultimo_id
            ORDER BY q.symbol
            """
        )

        return cursor.fetchall()
