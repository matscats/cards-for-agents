from __future__ import annotations

from fastapi import APIRouter

from inscard.modules.board.internal.application.ports.inbound import (
    CreateCard,
    CreateSprint,
    GetCard,
    ListSprintCards,
    ListSprints,
    UpdateCardStatus,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http import (
    create_card as create_card_route,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http import (
    create_sprint as create_sprint_route,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http import (
    get_card as get_card_route,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http import (
    list_sprint_cards as list_sprint_cards_route,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http import (
    list_sprints as list_sprints_route,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http import (
    update_card_status as update_card_status_route,
)


def build_router(
    *,
    create_card: CreateCard,
    create_sprint: CreateSprint,
    get_card: GetCard,
    list_sprint_cards: ListSprintCards,
    list_sprints: ListSprints,
    update_card_status: UpdateCardStatus,
) -> APIRouter:
    """Top-level board router. Each sub-route receives only the inbound port
    it depends on — no aggregate facade or BoardApplication is required.
    """
    router = APIRouter()
    create_sprint_route.register(router, create_sprint)
    list_sprints_route.register(router, list_sprints)
    create_card_route.register(router, create_card)
    list_sprint_cards_route.register(router, list_sprint_cards)
    get_card_route.register(router, get_card)
    update_card_status_route.register(router, update_card_status)
    return router
