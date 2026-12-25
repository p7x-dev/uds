"""Local stdio fixture for checking MCP clients."""
from mcp.server.fastmcp import FastMCP

app = FastMCP('debug-runtime-demo')


@app.tool()
def echo(value: str) -> str:
    """Return the input unchanged."""
    return value


@app.tool()
def fail() -> str:
    """Return a predictable MCP tool error."""
    raise ValueError('Intentional demo failure')


if __name__ == '__main__':
    app.run(transport='stdio')
