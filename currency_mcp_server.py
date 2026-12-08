from mcp.server.fastmcp import FastMCP

server = FastMCP("currency-mcp")

RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "MAD": 10.0,
    "GBP": 0.79
}


@server.tool()
def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
) -> str:
    """Convert an amount from one currency to another.Use this tool when the requested currency is not USD."""

    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in RATES or to_currency not in RATES:
        raise ValueError("Unsupported currency")

    amount_usd = amount / RATES[from_currency]
    result = amount_usd * RATES[to_currency]

    return f"{round(result, 2)} {to_currency}"


server.settings.port = 3337
server.run(transport="streamable-http")