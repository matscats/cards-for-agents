from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound.list_sprints import ListSprints
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.shared import sprint_view_to_dict


def register(mcp: FastMCP, list_sprints: ListSprints) -> None:
    @mcp.tool(name="list_sprints")
    async def handle() -> list[dict[str, Any]]:
        """List all sprints, most recent first."""
        views = await list_sprints.execute()
        return [sprint_view_to_dict(v) for v in views]
