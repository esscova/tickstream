
"""
Módulo responsável pela apresentação das cotações no terminal.
"""


def formatar(valor, casas=2, sinal=False):
    """Formata valores numéricos no padrão brasileiro."""

    try:
        numero = float(valor)

        if casas == 0:
            resultado = f"{numero:,.0f}"
        elif sinal:
            resultado = f"{numero:+,.{casas}f}"
        else:
            resultado = f"{numero:,.{casas}f}"

        #padrão americano -> brasileiro.
        return (
            resultado
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

    except (ValueError, TypeError):
        return "N/D"


def exibir_painel(cotacoes: dict) -> None:
    """Exibe todas as cotações em uma tabela fixa."""

    linhas = []

    cabecalho = (
        f"{'ATIVO':<10}"
        f"{'ÚLTIMO':>12}"
        f"{'VARIAÇÃO':>12}"
        f"{'VAR. %':>10}"
        f"{'VOLUME':>15}"
        f"{'MÁX.':>10}"
        f"{'MÍN.':>10}"
    )

    linhas.append("MONITOR DE COTAÇÕES - B3")
    linhas.append("=" * len(cabecalho))
    linhas.append(cabecalho)
    linhas.append("-" * len(cabecalho))

    for symbol, quote in sorted(cotacoes.items()):

        dados = quote.fields

        nome = dados.get("short_name", symbol)

        preco = formatar(dados.get("lp"))
        variacao = formatar(dados.get("ch"), sinal=True)
        percentual = formatar(dados.get("chp"), sinal=True)
        volume = formatar(dados.get("volume"), casas=0)
        maxima = formatar(dados.get("high_price"))
        minima = formatar(dados.get("low_price"))

        linha = (
            f"{nome:<10}"
            f"{preco:>12}"
            f"{variacao:>12}"
            f"{percentual:>9}%"
            f"{volume:>15}"
            f"{maxima:>10}"
            f"{minima:>10}"
        )

        linhas.append(linha)

    linhas.append("-" * len(cabecalho))
    linhas.append(f"Ativos recebidos: {len(cotacoes)}")

    #limpar a tela e reposiciona o cursor
    print("\033[2J\033[H", end="")
    print("\n".join(linhas), flush=True)
