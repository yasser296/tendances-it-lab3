from mcp.server.fastmcp import FastMCP

server = FastMCP("weather-mcp")

WEATHER = {
    "barcelona": {
        "summer": "Hot and sunny",
        "winter": "Mild and sometimes rainy"
    },
    "paris": {
        "summer": "Warm and sometimes rainy",
        "winter": "Cold and cloudy"
    },
    "rabat": {
        "summer": "Warm and sunny",
        "winter": "Mild and rainy"
    }
}


@server.tool()
def get_weather(destination: str, month: int) -> str:
    """Return illustrative seasonal weather.Month must be an integer from 1 to 12, for example 7 for July."""

    if month < 1 or month > 12:
        raise ValueError("Invalid month")

    season = "summer" if 6 <= month <= 8 else "winter"

    if month not in [6, 7, 8, 12, 1, 2]:
        return "No seasonal information available"

    city_weather = WEATHER.get(destination.lower().strip(), {})

    return city_weather.get(season, "Weather unavailable")


server.settings.port = 3336
server.run(transport="streamable-http")