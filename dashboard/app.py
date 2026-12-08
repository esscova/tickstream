
"""
Dashboard do Tickstream.
"""

import streamlit as st
from src.history import consultar_ativos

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
