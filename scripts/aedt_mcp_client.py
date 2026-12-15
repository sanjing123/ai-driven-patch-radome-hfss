"""Small CLI client for the local PyAEDT-MCP HTTP server.

Examples:
    python aedt_mcp_client.py --list-tools
    python aedt_mcp_client.py check_aedt_status
    python aedt_mcp_client.py run_python_code --args-file request.json
"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
import sys

from fastmcp import Client


async def run(args: argparse.Namespace) -> int:
    # FastMCP 4/MCP SDK 2026 can negotiate a stateless protocol era over HTTP.
    # PyAEDT-MCP 0.6.1 scopes its connected AEDT handle to one MCP session, so
    # pin the classic initialize handshake to keep that session identity.
    async with Client(args.url, timeout=args.timeout, mode="legacy") as client:
        if args.list_tools:
            tools = await client.list_tools()
            for tool in tools:
                print(f"{tool.name}\t{(tool.description or '').splitlines()[0]}")
            return 0

        payload = {}
        if args.code_file:
            payload = {"code": Path(args.code_file).read_text(encoding="utf-8")}
        elif args.args_file:
            payload = json.loads(Path(args.args_file).read_text(encoding="utf-8-sig"))
        elif args.args_json:
            payload = json.loads(args.args_json)

        if args.show_schema:
            tools = await client.list_tools()
            tool = next(t for t in tools if t.name == args.tool)
            print(json.dumps(tool.inputSchema, ensure_ascii=False, indent=2))
            return 0

        result = await client.call_tool(args.tool, payload)
        if args.json:
            print(json.dumps(result.structured_content, ensure_ascii=False, indent=2, default=str))
        else:
            for item in result.content:
                text = getattr(item, "text", None)
                if text is not None:
                    print(text)
                else:
                    print(item)
            if result.structured_content is not None:
                print(json.dumps(result.structured_content, ensure_ascii=False, indent=2, default=str))
        return 1 if result.is_error else 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("tool", nargs="?")
    parser.add_argument("--url", default="http://127.0.0.1:8765/mcp")
    parser.add_argument("--timeout", type=float, default=3600)
    parser.add_argument("--args-json")
    parser.add_argument("--args-file")
    parser.add_argument("--code-file")
    parser.add_argument("--list-tools", action="store_true")
    parser.add_argument("--show-schema", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not args.list_tools and not args.tool:
        parser.error("tool is required unless --list-tools is used")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    return asyncio.run(run(args))


if __name__ == "__main__":
    raise SystemExit(main())
