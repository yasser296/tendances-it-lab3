from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "finance-mcp",
    host="127.0.0.1",
    port=3333
)


@server.tool()
def estimate_budget(destination: str, days: int) -> str:
    """Estimate travel budget in USD."""
    base_cost = 100
    return f"{base_cost * days} USD"


if __name__ == "__main__":
    server.run(transport="streamable-http")