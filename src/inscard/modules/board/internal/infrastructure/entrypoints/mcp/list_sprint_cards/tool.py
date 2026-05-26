from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound.list_sprint_cards import (
    ListSprintCards,
    ListSprintCardsInput,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.shared import (
    card_view_to_dict,
    errors_to_dict,
)


def register(mcp: FastMCP, list_sprint_cards: ListSprintCards) -> None:
    @mcp.tool(name="list_sprint_cards")
    async def handle(sprint_id: str) -> dict[str, Any] | list[dict[str, Any]]:
        """List all cards in a sprint."""
        result = await list_sprint_cards.execute(ListSprintCardsInput(sprint_id=sprint_id))
        return result.fold(
            on_err=errors_to_dict,
            on_ok=lambda views: [card_view_to_dict(v) for v in views],
        )
