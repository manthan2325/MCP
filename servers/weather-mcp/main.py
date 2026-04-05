from mcp.server.fastmcp import FastMCP
from tools.weather import get_weather
from typing import Dict,Any

mcp = FastMCP("Weather checker")

@mcp.tool()
async def check_weather(location: str) -> str:
    """
    Checks the weather for a given location
    """
    return get_weather(location)
   
if __name__ == "__main__":
    mcp.run(transport="stdio")