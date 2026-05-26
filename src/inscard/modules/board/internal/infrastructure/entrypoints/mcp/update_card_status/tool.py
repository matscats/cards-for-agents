from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound.update_card_status import (
    UpdateCardStatus,
    UpdateCardStatusInput,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.shared import (
    card_view_to_dict,
    errors_to_dict,
)


def register(mcp: FastMCP, update_card_status: UpdateCardStatus) -> None:
    @mcp.tool(name="update_card_status")
    async def handle(card_id: str, status: str) -> dict[str, Any]:
        """Update a card's status. Valid values: backlog, in_progress, done."""
        result = await update_card_status.execute(UpdateCardStatusInput(card_id=card_id, status=status))
        return result.fold(on_err=errors_to_dict, on_ok=card_view_to_dict)
