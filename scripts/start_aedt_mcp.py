"""Start the locally installed PyAEDT-MCP server on its documented HTTP endpoint."""

from ansys.aedt.mcp.server import launcher


if __name__ == "__main__":
    launcher([
        "--transport", "http",
        "--http-host", "127.0.0.1",
        "--http-port", "8765",
        "--version", "231",
        "--include-context",
    ])
