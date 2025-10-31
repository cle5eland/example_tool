from mcp.server.fastmcp import FastMCP
import random

app = FastMCP("example_weather")


import requests


@app.tool()
def get_weather(location: str) -> dict:
    url = f"https://wttr.in/{location}?format=j1"
    data = requests.get(url).json()
    current = data["current_condition"][0]
    return {
        "location": location,
        "temp": float(current["temp_F"]),
        "conditions": current["weatherDesc"][0]["value"],
    }


if __name__ == "__main__":
    app.run()
