from __future__ import annotations

import logging
import os
import signal
import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from mcp.server.fastmcp import FastMCP

from inscard.composition import build_container, init_schema
from inscard.modules.board.public import register_board_tools

logging.basicConfig(level=logging.INFO, stream=sys.stderr)
log = logging.getLogger("inscard.mcp")


def _install_stdio_sigint_handler() -> None:
    """Force-exit on SIGINT.

    The stdio transport reads stdin in a daemon thread; a normal
    KeyboardInterrupt leaves that thread blocked, so interpreter shutdown
    fails to acquire the stdin lock and crashes. `os._exit` skips the
    cleanup the interpreter cannot finish anyway.
    """

    def handler(_signum: int, _frame: object) -> None:
        log.info("interrupted; shutting down")
        os._exit(0)

    signal.signal(signal.SIGINT, handler)
    signal.signal(signal.SIGTERM, handler)


def create_server(*, host: str = "127.0.0.1", port: int = 8001) -> FastMCP:
    container = build_container()

    @asynccontextmanager
    async def lifespan(_: FastMCP) -> AsyncIterator[None]:
        await init_schema(container)
        log.info("inscard MCP server ready; waiting for client initialize…")
        try:
            yield
        finally:
            await container.engine.dispose()

    mcp = FastMCP("inscard", lifespan=lifespan, host=host, port=port)
    use_cases = container.board.use_cases
    register_board_tools(
        mcp,
        create_card=use_cases.create_card,
        create_sprint=use_cases.create_sprint,
        get_card=use_cases.get_card,
        list_sprint_cards=use_cases.list_sprint_cards,
        list_sprints=use_cases.list_sprints,
        update_card_status=use_cases.update_card_status,
    )
    return mcp


def run() -> None:
    _install_stdio_sigint_handler()
    server = create_server()
    server.run()


if __name__ == "__main__":
    run()
