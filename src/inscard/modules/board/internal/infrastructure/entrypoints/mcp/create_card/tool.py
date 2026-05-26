from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound.create_card import (
    CreateCard,
    CreateCardInput,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.shared import (
    card_view_to_dict,
    errors_to_dict,
)


def register(mcp: FastMCP, create_card: CreateCard) -> None:
    @mcp.tool(name="create_card")
    async def handle(
        sprint_id: str,
        title: str,
        context: str,
        acceptance_criteria: list[str] | None = None,
        technical_tasks: list[str] | None = None,
        references: list[str] | None = None,
    ) -> dict[str, Any]:
        """Create a structured card on a sprint. Use this to convert a raw spec into a card."""
        result = await create_card.execute(
            CreateCardInput(
                sprint_id=sprint_id,
                title=title,
                context=context,
                acceptance_criteria=acceptance_criteria or [],
                technical_tasks=technical_tasks or [],
                references=references or [],
            )
        )
        return result.fold(on_err=errors_to_dict, on_ok=card_view_to_dict)
