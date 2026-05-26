from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from inscard.modules.board.internal.application.ports.inbound.create_card import CreateCardInput
    from inscard.modules.board.internal.application.ports.inbound.create_sprint import (
        CreateSprintInput,
    )
    from inscard.modules.board.internal.application.ports.inbound.get_card import GetCardInput
    from inscard.modules.board.internal.application.ports.inbound.list_sprint_cards import (
        ListSprintCardsInput,
    )
    from inscard.modules.board.internal.application.ports.inbound.update_card_status import (
        UpdateCardStatusInput,
    )
    from inscard.modules.board.internal.application.views import CardView, SprintView
    from inscard.modules.core.public import DomainError, Result


class BoardClient(Protocol):
    """Public contract of the board feature — the "client stub".

    Whether in-process (current `BoardFacade`) or remote (a future
    `BoardHttpClient` / `BoardGrpcClient`), consumers hold a `BoardClient`.
    Extracting `board` into its own microservice tomorrow swaps the
    implementation; this Protocol stays unchanged. Wired in the
    composition root.
    """

    async def create_sprint(self, data: CreateSprintInput) -> Result[SprintView, list[DomainError]]: ...

    async def list_sprints(self) -> list[SprintView]: ...

    async def create_card(self, data: CreateCardInput) -> Result[CardView, list[DomainError]]: ...

    async def get_card(self, data: GetCardInput) -> Result[CardView, list[DomainError]]: ...

    async def list_sprint_cards(self, data: ListSprintCardsInput) -> Result[list[CardView], list[DomainError]]: ...

    async def update_card_status(self, data: UpdateCardStatusInput) -> Result[CardView, list[DomainError]]: ...
