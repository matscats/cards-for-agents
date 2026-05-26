from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound.create_sprint import (
    CreateSprint,
    CreateSprintInput,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.shared import (
    errors_to_dict,
    sprint_view_to_dict,
)


def register(mcp: FastMCP, create_sprint: CreateSprint) -> None:
    @mcp.tool(name="create_sprint")
    async def handle(name: str) -> dict[str, Any]:
        """Create a new sprint."""
        result = await create_sprint.execute(CreateSprintInput(name=name))
        return result.fold(on_err=errors_to_dict, on_ok=sprint_view_to_dict)
