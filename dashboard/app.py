
"""
Dashboard do Tickstream.
"""

import streamlit as st
from datetime import date, datetime, time

from src.history import (
    consultar_ativos,
    consultar_ultimas_cotacoes,
    consultar_historico_periodo,
    resumir_historico
)

#streamlit
st.set_page_config(
    page_title="Tickstream",
    page_icon="📈",
    layout="wide",
)

st.title("Tickstream")
st.caption("Monitoramento e histórico do mercado financeiro")

st.divider()

#dados
@st.fragment(run_every='5s')
def atualizar_dashboard():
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


        st.divider()

        st.subheader("Histórico individual")

        # Seleção do ativo
        simbolos = [
            ativo[0] for ativo in ativos
        ]

        ativo_selecionado = st.selectbox(
            "Selecione o ativo",
            simbolos,
            format_func=lambda simbolo: simbolo.replace(
                "BMFBOVESPA:", ""
            ),
        )

        #janela
        col1, col2 = st.columns(2)

        with col1:
            data_inicio = st.date_input(
                "Data inicial",
                value=date.today(),
            )

        with col2:
            data_fim = st.date_input(
                "Data final",
                value=date.today(),
            )

        if data_inicio > data_fim:
            st.error("A data inicial não pode ser posterior à data final.")

        else:
            inicio = datetime.combine(
                data_inicio,
                time.min,
            ).astimezone().isoformat(timespec="seconds")

            fim = datetime.combine(
                data_fim,
                time.max,
            ).astimezone().isoformat(timespec="seconds")

            historico = consultar_historico_periodo(
                ativo_selecionado,
                inicio,
                fim,
            )

            st.write(
                f"Registros encontrados: {len(historico)}"
            )

            if historico:
                #metricas de um ativo
                resumo = resumir_historico(
                    ativo_selecionado,
                    inicio,
                    fim,
                )

                col1, col2, col3, col4, col5 = st.columns(5)

                col1.metric(
                    "Primeiro preço",
                    f"R$ {resumo['primeiro_preco']:.2f}"
                    if resumo["primeiro_preco"] is not None else "N/D",
                )

                col2.metric(
                    "Último preço",
                    f"R$ {resumo['ultimo_preco']:.2f}"
                    if resumo["ultimo_preco"] is not None else "N/D",
                )

                col3.metric(
                    "Máxima",
                    f"R$ {resumo['maior_preco']:.2f}"
                    if resumo["maior_preco"] is not None else "N/D",
                )

                col4.metric(
                    "Mínima",
                    f"R$ {resumo['menor_preco']:.2f}"
                    if resumo["menor_preco"] is not None else "N/D",
                )

                col5.metric(
                    "Variação",
                    f"{resumo['variacao_percentual']:.2f}%"
                    if resumo["variacao_percentual"] is not None else "N/D",
                )
                #plot deste ativo
                dados_grafico = [
                    {
                        "Horário": datetime.fromisoformat(registro[2]),
                        "Preço": registro[3],
                    }
                    for registro in historico
                    if registro[3] is not None
                ]

                if dados_grafico:
                    st.line_chart(
                        dados_grafico,
                        x="Horário",
                        y="Preço",
                        x_label="Horário",
                        y_label="Preço (R$)",
                        width='stretch',
                    )
                else:
                    st.warning("Não existem preços disponíveis nesse período.")
            else:
                st.info("Nenhum registro encontrado para o período selecionado.")



atualizar_dashboard()