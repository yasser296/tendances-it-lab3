from mcp.server.fastmcp import FastMCP

server = FastMCP("travel-search-mcp")

DESTINATIONS = {
    "barcelona": [
        "Sagrada Familia",
        "Park Guell",
        "Gothic Quarter",
        "Barceloneta Beach",
        "Picasso Museum"
    ],
    "paris": [
        "Eiffel Tower",
        "Louvre Museum",
        "Arc de Triomphe",
        "Montmartre"
    ],
    "rabat": [
        "Hassan Tower",
        "Kasbah of the Udayas",
        "Chellah",
        "Mohammed VI Museum"
    ]
}


@server.tool()
def search_destination(destination: str) -> list[str]:
    """Find tourist attractions in a destination using a demo dataset."""
    return DESTINATIONS.get(
        destination.lower().strip(),
        ["No information available for this destination"]
    )


server.settings.port = 3335
server.run(transport="streamable-http")