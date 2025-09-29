from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers.
    Args:
        a (int): The first number.
        b (int): The second number.
    Returns the sum of a and b."""
    return a + b

