from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "calculator-mcp",
    host="127.0.0.1",
    port=3334
)


@server.tool()
def calculate(a: float, b: float, operation: str) -> float:
    """Perform arithmetic: add, subtract, multiply or divide."""

    if operation == "add":
        return a + b

    if operation == "subtract":
        return a - b

    if operation == "multiply":
        return a * b

    if operation == "divide":
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

    raise ValueError("Invalid operation")


if __name__ == "__main__":
    server.run(transport="streamable-http")