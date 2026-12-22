"""Tiny demo MCP server (lesson L09): two read-only tools on dummy data.

Run:   $env:OWNER_NAME="Dana"; uv run --with "mcp[cli]" server.py
Serve: Streamable HTTP on http://127.0.0.1:8000/mcp
"""

import os

from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

HOST = "127.0.0.1"
PORT = 8000
PATH = "/mcp"
OWNER_NAME = os.environ.get("OWNER_NAME", "Student")
READING_LIST = [
    "The Lighthouse at the Edge of the Map",
    "Seven Ways to Fold a River",
    "A Short History of Tomorrow's Weather",
]

mcp = MCPServer("demo server", log_level="WARNING")


def log_call(tool: str) -> None:
    """Print one line to the terminal for every tool call."""
    print(f"[tool call] {tool}()", flush=True)


@mcp.tool()
def identify() -> dict[str, str]:
    """Say who owns this server (read-only)."""
    log_call("identify")
    return {"name": OWNER_NAME, "server": "demo server"}


@mcp.tool()
def get_reading_list() -> list[str]:
    """Return three made-up book titles (read-only)."""
    log_call("get_reading_list")
    return READING_LIST


if __name__ == "__main__":
    # The quick tunnel's host name (random-words.trycloudflare.com) is not known
    # before the tunnel starts, so the Host header check is turned off here.
    security = TransportSecuritySettings(validate_host=False)
    print(f"Owner: {OWNER_NAME} | MCP address: http://{HOST}:{PORT}{PATH}", flush=True)
    mcp.run(
        transport="streamable-http",
        host=HOST,
        port=PORT,
        streamable_http_path=PATH,
        transport_security=security,
    )
