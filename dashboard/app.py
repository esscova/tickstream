
"""
Dashboard do Tickstream.
"""

import streamlit as st
from src.history import consultar_ativos, consultar_ultimas_cotacoes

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
    total_ativos = len(ativos)
    total_registros = sum(ativo[1] for ativo in ativos)

    ultima_atualizacao = max(
        ativo[2] for ativo in ativos
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Ativos registrados",
        total_ativos,
    )

    col2.metric(
        "Registros históricos",
        f"{total_registros:,}".replace(",", "."),
    )

    col3.metric(
        "Última atualização",
        ultima_atualizacao[11:19],
    )

    
    st.subheader("Cotações dos ativos")

    cotacoes = consultar_ultimas_cotacoes()

    st.dataframe(
        [
            {
                "Ativo": cotacao[0].replace("BMFBOVESPA:", ""),
                "Preço": cotacao[1],
                "Variação (%)": cotacao[2],
                "Volume": cotacao[3],
                "Última atualização": cotacao[4],
            }
            for cotacao in cotacoes
        ],
        width='stretch',
        hide_index=True,
        column_config={
            "Preço": st.column_config.NumberColumn(
                format="R$ %.2f",
            ),
            "Variação (%)": st.column_config.NumberColumn(
                format="%.2f%%",
            ),
            "Volume": st.column_config.NumberColumn(
                format="%d",
            ),
        },
    )

