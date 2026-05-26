from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from inscard.modules.board.internal.application.ports.inbound import (
    CreateCard,
    CreateSprint,
    GetCard,
    ListSprintCards,
    ListSprints,
    UpdateCardStatus,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp import (
    create_card as create_card_tool,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp import (
    create_sprint as create_sprint_tool,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp import (
    get_card as get_card_tool,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp import (
    list_sprint_cards as list_sprint_cards_tool,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp import (
    list_sprints as list_sprints_tool,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp import (
    update_card_status as update_card_status_tool,
)


def register_board_tools(
    mcp: FastMCP,
    *,
    create_card: CreateCard,
    create_sprint: CreateSprint,
    get_card: GetCard,
    list_sprint_cards: ListSprintCards,
    list_sprints: ListSprints,
    update_card_status: UpdateCardStatus,
) -> None:
    """Top-level board MCP registration. Each tool receives only the inbound
    port it depends on.
    """
    list_sprints_tool.register(mcp, list_sprints)
    create_sprint_tool.register(mcp, create_sprint)
    list_sprint_cards_tool.register(mcp, list_sprint_cards)
    get_card_tool.register(mcp, get_card)
    create_card_tool.register(mcp, create_card)
    update_card_status_tool.register(mcp, update_card_status)
