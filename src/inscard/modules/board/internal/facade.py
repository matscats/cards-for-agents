from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.inbound import (
    CreateCard,
    CreateCardInput,
    CreateSprint,
    CreateSprintInput,
    GetCard,
    GetCardInput,
    ListSprintCards,
    ListSprintCardsInput,
    ListSprints,
    UpdateCardStatus,
    UpdateCardStatusInput,
)
from inscard.modules.board.internal.application.views import CardView, SprintView
from inscard.modules.board.public.client import BoardClient
from inscard.modules.core.public import DomainError, Result


@dataclass(slots=True)
class BoardFacade(BoardClient):
    """In-process adapter for the public `BoardClient` Protocol — delegates
    to the per-use-case inbound ports. The explicit `BoardClient` base
    catches contract drift at class-load time, not at first request.
    Internal entrypoints do NOT go through this; they receive each use case
    directly via composition.
    """

    create_card_uc: CreateCard
    create_sprint_uc: CreateSprint
    get_card_uc: GetCard
    list_sprint_cards_uc: ListSprintCards
    list_sprints_uc: ListSprints
    update_card_status_uc: UpdateCardStatus

    async def create_sprint(self, data: CreateSprintInput) -> Result[SprintView, list[DomainError]]:
        return await self.create_sprint_uc.execute(data)

    async def list_sprints(self) -> list[SprintView]:
        return await self.list_sprints_uc.execute()

    async def create_card(self, data: CreateCardInput) -> Result[CardView, list[DomainError]]:
        return await self.create_card_uc.execute(data)

    async def get_card(self, data: GetCardInput) -> Result[CardView, list[DomainError]]:
        return await self.get_card_uc.execute(data)

    async def list_sprint_cards(self, data: ListSprintCardsInput) -> Result[list[CardView], list[DomainError]]:
        return await self.list_sprint_cards_uc.execute(data)

    async def update_card_status(self, data: UpdateCardStatusInput) -> Result[CardView, list[DomainError]]:
        return await self.update_card_status_uc.execute(data)
