
"""
Dashboard do Tickstream.
"""

import sqlite3
from pathlib import Path
import streamlit as st

#bd
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "tickstream.db"


def consultar_ativos():
    """Retorna os ativos disponíveis no histórico."""

    with sqlite3.connect(DB_PATH) as conexao:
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


#streamlit
st.set_page_config(
    page_title="Tickstream",
    page_icon="📈",
    layout="wide",
)

st.title("Tickstream")
st.caption("Monitoramento e histórico do mercado financeiro")

st.divider()

#query
ativos = consultar_ativos()

if not ativos:
    st.warning("Nenhum registro encontrado no banco de dados.")

else:
    st.subheader("Ativos monitorados")

    st.metric(
        "Ativos registrados",
        len(ativos),
    )

    st.metric(
        "Registros históricos",
        sum(ativo[1] for ativo in ativos),
    )

    st.dataframe(
        [
            {
                "Ativo": ativo[0],
                "Registros": ativo[1],
                "Última atualização": ativo[2],
            }
            for ativo in ativos
        ],
        use_container_width=True,
        hide_index=True,
    )
