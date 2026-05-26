from __future__ import annotations

import argparse
import sys
from contextlib import suppress
from typing import Literal, get_args

Command = Literal["http", "mcp"]
McpTransport = Literal["stdio", "streamable-http", "sse"]


def main() -> None:
    parser = argparse.ArgumentParser(prog="inscard", description="inscard backend")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("http", help="run the HTTP API (uvicorn on :8000)")

    mcp = sub.add_parser("mcp", help="run the MCP server (stdio by default)")
    mcp.add_argument(
        "--transport",
        choices=get_args(McpTransport),
        default="stdio",
        help="MCP transport (default: stdio, for Claude Desktop)",
    )
    mcp.add_argument("--host", default="127.0.0.1")
    mcp.add_argument("--port", type=int, default=8001)

    args = parser.parse_args()
    cmd: Command = args.cmd

    match cmd:
        case "http":
            from inscard.apps.http_app import run as run_http

            run_http()

        case "mcp":
            from inscard.apps.mcp_app import _install_stdio_sigint_handler, create_server

            if args.transport == "stdio":
                _install_stdio_sigint_handler()
            server = create_server(host=args.host, port=args.port)
            with suppress(KeyboardInterrupt):
                server.run(transport=args.transport)

        case _:
            parser.print_help()
            sys.exit(2)


if __name__ == "__main__":
    main()
