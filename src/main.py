import asyncio

from src.config import MAX_RECONNECT_INTERVAL, RECONNECT_INTERVAL

from src.tradingview_client import (
    conectar,
    inscrever_ativos,
    receber_mensagens,
)

from src.quote import Quote
from src.terminal import PainelTerminal
from src.history import registrar_cotacao


async def aguardar_reconexao(intervalo):
    """Aguarda antes de tentar restabelecer a conexão."""

    await asyncio.sleep(intervalo)

    return min(
        intervalo * 2,
        MAX_RECONNECT_INTERVAL,
    )


async def main():
    cotacoes = {}
    intervalo = RECONNECT_INTERVAL

    with PainelTerminal() as painel:

        while True:
            ws = None

            try:
                ws, quote_session = await conectar()

                await inscrever_ativos(ws, quote_session)

                painel.atualizar(
                    cotacoes,
                    status="CONECTADO",
                )

                # conn restabelecida :: reinicia o interval
                intervalo = RECONNECT_INTERVAL

                async for mensagem in receber_mensagens(ws):

                    if mensagem.get("m") != "qsd":
                        continue

                    parametros = mensagem.get("p", [])

                    if len(parametros) < 2:
                        continue

                    payload = parametros[1]

                    symbol = payload.get("n")
                    dados = payload.get("v", {})

                    if not symbol or not isinstance(dados, dict):
                        continue

                    quote = cotacoes.setdefault(
                        symbol,
                        Quote(symbol=symbol),
                    )

                    if quote.update(dados):
                        registrar_cotacao(quote)
                        painel.atualizar(
                            cotacoes,
                            registrar_horario=True,
                        )

            except asyncio.CancelledError:
                raise

            except Exception as erro:
                painel.atualizar(
                    cotacoes,
                    status="DESCONECTADO",
                )

                print(f"Falha na conexão: {erro}")

            finally:
                if ws is not None:
                    try:
                        await ws.close()
                    except Exception as erro:
                        print(f"Erro ao encerrar conexão: {erro}")

            intervalo = await aguardar_reconexao(intervalo)


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")

