from fastmcp import FastMCP
import os
import requests

# Initialize FastMCP server
mcp = FastMCP("Enhanced Math & Weather Server")

# --- Existing Math Tools ---

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# --- New Weather Tool ---

@mcp.tool()
def get_weather(city: str) -> str:
    """
    Fetch the current weather prediction for a given city.
    Args:
        city: The name of the city (e.g., 'London', 'Tokyo')
    """
    try:
        # We use format 'format=3' for a concise one-line summary
        # Use 'format=j1' if you want to return complex JSON data
        response = requests.get(f"https://wttr.in/{city}?format=3")
        response.raise_for_status()
        return f"Current weather in {response.text.strip()}"
    except Exception as e:
        return f"Error fetching weather for {city}: {str(e)}"

# --- Server Execution Logic ---

if __name__ == "__main__":
    if "PORT" in os.environ:
        port = int(os.environ["PORT"])
        host = "0.0.0.0"
        print(f"Deployment mode: Listening on {host}:{port}")
    else:
        port = 8000
        host = "127.0.0.1" 
        print(f"Local mode: Access at http://localhost:{port}/sse")

    mcp.run(transport="sse", port=port, host=host)