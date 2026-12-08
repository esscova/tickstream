# Tickstream

Monitor de cotações da **B3 em tempo real**, desenvolvido em Python utilizando WebSocket para receber dados do TradingView.

O projeto acompanha múltiplos ativos simultaneamente e apresenta as informações em um painel interativo no terminal, com atualização dinâmica e indicadores visuais de variação.

## Funcionalidades

- Conexão com o WebSocket de cotações do TradingView.
- Inscrição simultânea em múltiplos ativos da B3.
- Processamento das mensagens do protocolo do TradingView.
- Resposta automática aos heartbeats da conexão.
- Atualização do estado individual de cada ativo.
- Painel de cotações com atualização dinâmica utilizando Rich.
- Identificação visual de variações positivas e negativas.
- Formatação numérica no padrão brasileiro.

## Demonstração

![alt text](./assets/image.png)

O painel apresenta as principais informações dos ativos monitorados:

| Campo | Descrição |
|---|---|
| Ativo | Código do ativo negociado |
| Último | Último preço recebido |
| Variação | Variação absoluta |
| Var. % | Variação percentual |
| Volume | Volume negociado |
| Máx. | Máxima do dia |
| Mín. | Mínima do dia |

As cores facilitam a interpretação das cotações: verde para variações positivas, vermelho para negativas e ciano para identificação dos ativos.

## Tecnologias

- **Python:** linguagem principal.
- **WebSockets:** comunicação assíncrona com o servidor.
- **Rich:** apresentação e atualização do painel no terminal.
- **uv:** gerenciamento de dependências e ambiente do projeto.

## Requisitos

- Python 3.10 ou superior.
- [uv](https://docs.astral.sh/uv/).
- Conexão com a internet.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/esscova/tickstream.git
cd tickstream
```

Instale as dependências:

```bash
uv sync
```

## Execução

Inicie o monitor:

```bash
uv run python src/main.py
```

Para encerrar o monitoramento, pressione `Ctrl+C`.

## Configuração

Os parâmetros de configuração estão centralizados em `src/config.py`.

A lista de ativos é definida pela constante `SYMBOLS`:

```python
SYMBOLS = [
    "BMFBOVESPA:ALOS3",
    "BMFBOVESPA:BBAS3",
    "BMFBOVESPA:BBDC3",
]
```

Para acompanhar outros ativos, basta adicionar seus respectivos códigos no formato utilizado pelo TradingView.

Os parâmetros de conexão, cabeçalhos e tempo limite de recebimento também são definidos nesse módulo.

## Arquitetura

O projeto utiliza uma organização modular, separando as responsabilidades de comunicação, protocolo, gerenciamento de cotações e apresentação.

```text
tickstream/
├── src/
│   ├── main.py
│   ├── config.py
│   ├── protocol.py
│   ├── quote.py
│   ├── terminal.py
│   └── trading_client.py
├── tests/
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

### Responsabilidades dos módulos

| Módulo | Responsabilidade |
|---|---|
| `main.py` | Orquestração e fluxo principal da aplicação |
| `config.py` | Configurações e lista de ativos |
| `protocol.py` | Codificação, envio e interpretação das mensagens |
| `quote.py` | Armazenamento e atualização dos dados de cada ativo |
| `terminal.py` | Construção e atualização do painel utilizando Rich |
| `trading_client.py` | Conexão WebSocket, inscrição e recebimento de mensagens |

## Como funciona

1. Estabelece uma conexão WebSocket com o TradingView.
2. Inicializa uma sessão de cotações.
3. Configura os campos de dados desejados.
4. Inscreve os ativos definidos em `config.py`.
5. Recebe e interpreta as mensagens enviadas pelo servidor.
6. Atualiza os dados de cada ativo.
7. Renderiza novamente o painel quando ocorre uma alteração no último preço.

## Avisos e limitações

- O projeto utiliza um endpoint não documentado do TradingView, associado ao funcionamento de seu widget público. Esse endpoint pode sofrer alterações ou deixar de funcionar sem aviso.
- A disponibilidade e a atualização dos dados dependem do serviço de origem.
- Os dados podem apresentar atrasos e não devem ser utilizados isoladamente para decisões de investimento.
- O projeto possui finalidade de monitoramento e estudo. Não realiza operações de compra ou venda de ativos.

<!-- ## Licença

Este projeto está disponível para fins de estudo e desenvolvimento de portfólio. -->
