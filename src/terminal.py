
"""
Módulo responsável pela apresentação das cotações no terminal.
"""

from rich.console import Console, Group
from rich.live import Live
from rich.table import Table
from rich.text import Text
from datetime import datetime

console = Console()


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

        return (
            resultado
            .replace(",", "@")
            .replace(".", ",")
            .replace("@", ".")
        )

    except (ValueError, TypeError):
        return "N/D"


def estilo_variacao(valor):
    """Define a cor de acordo com a variação."""

    try:
        numero = float(valor)

        if numero > 0:
            return "bold green"
        elif numero < 0:
            return "bold red"

        return "dim"

    except (ValueError, TypeError):
        return "dim"


def criar_tabela(cotacoes: dict) -> Table:
    """Monta a tabela com as cotações recebidas."""

    tabela = Table(
        title="[bold cyan]MONITOR DE COTAÇÕES - B3[/bold cyan]",
        caption=f"Ativos recebidos: {len(cotacoes)}",
        header_style="bold cyan",
        border_style="bright_black",
        expand=True,
    )

    tabela.add_column("ATIVO", style="bold cyan")
    tabela.add_column("EMPRESA", max_width=28, no_wrap=True, overflow="ellipsis")
    tabela.add_column("TIPO", justify="center")
    tabela.add_column("ÚLTIMO", justify="right")
    tabela.add_column("VARIAÇÃO", justify="right")
    tabela.add_column("VAR. %", justify="right")
    tabela.add_column("VOLUME", justify="right", style="dim")
    tabela.add_column("MÁX.", justify="right", style="dim")
    tabela.add_column("MÍN.", justify="right", style="dim")

    if not cotacoes:
        tabela.add_row(
            "Aguardando cotações...",
            "-", "-", "-", "-", "-", "-"
        )
        return tabela

    for symbol, quote in sorted(cotacoes.items()):
        dados = quote.fields

        empresa = dados.get("description", "N/D")
        tipos = {"stock":"Ação", "fund":"Fundo"}
        tipo = tipos.get(dados.get("type"), "N/D")
        nome = dados.get("short_name", symbol)
        variacao = dados.get("ch")
        percentual = dados.get("chp")

        tabela.add_row(
            nome,
            empresa,
            tipo,
            formatar(dados.get("lp")),
            f"[{estilo_variacao(variacao)}]"
            f"{formatar(variacao, sinal=True)}[/]",
            f"[{estilo_variacao(percentual)}]"
            f"{formatar(percentual, sinal=True)}%[/]",
            formatar(dados.get("volume"), casas=0),
            formatar(dados.get("high_price")),
            formatar(dados.get("low_price")),
        )

    return tabela

class PainelTerminal:
    """Controla a exibição e atualização do painel."""

    def __init__(self):
        self.status = "CONECTANDO"
        self.cotacoes = {}
        self.ultima_atualizacao = None

        self.live = Live(
            self.criar_painel(),
            console=console,
            refresh_per_second=4,
            transient=False,
        )

    def criar_painel(self):
        """Monta o painel completo."""

        if self.status == "CONECTADO":
            indicador = "\n[bold green]● CONECTADO AO TRADINGVIEW[/]"
        elif self.status == "DESCONECTADO":
            indicador = "\n[bold red]● DESCONECTADO[/]"
        else:
            indicador = "\n[bold yellow]● CONECTANDO...[/]"

        status = Text.from_markup(indicador)

        if self.ultima_atualizacao:
            horario = Text(
                f"Última atualização: {self.ultima_atualizacao}",
                style="dim",
            )
        else:
            horario = Text(
                "Aguardando primeira cotação...",
                style="dim",
            )

        return Group(
            status,
            horario,
            criar_tabela(self.cotacoes),
        )

    def __enter__(self):
        self.live.start()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.live.stop()

    def atualizar(
        self,
        cotacoes: dict,
        status: str = None,
        registrar_horario: bool = False,
    ):
        if status is not None:
            self.status = status

        self.cotacoes = cotacoes

        if registrar_horario:
            self.ultima_atualizacao = datetime.now().strftime(
                "%d/%m/%Y %H:%M:%S"
            )

        self.live.update(self.criar_painel(), refresh=True)
