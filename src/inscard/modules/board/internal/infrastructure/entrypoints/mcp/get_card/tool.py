from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound.get_card import GetCard, GetCardInput
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.shared import (
    card_view_to_dict,
    errors_to_dict,
)


def register(mcp: FastMCP, get_card: GetCard) -> None:
    @mcp.tool(name="get_card")
    async def handle(card_id: str) -> dict[str, Any]:
        """Read a single card with full AI-friendly content."""
        result = await get_card.execute(GetCardInput(card_id=card_id))
        return result.fold(on_err=errors_to_dict, on_ok=card_view_to_dict)
