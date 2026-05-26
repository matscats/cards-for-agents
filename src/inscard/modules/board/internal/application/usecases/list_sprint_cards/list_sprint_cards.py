from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.inbound.list_sprint_cards import (
    ListSprintCardsInput,
)
from inscard.modules.board.internal.application.ports.outbound import BoardUnitOfWorkFactory
from inscard.modules.board.internal.application.views import CardView
from inscard.modules.board.internal.domain.errors import SprintNotFound
from inscard.modules.core.public import DomainError, Err, Id, Ok, Result


@dataclass(slots=True)
class ListSprintCards:
    uow_factory: BoardUnitOfWorkFactory

    async def execute(self, data: ListSprintCardsInput) -> Result[list[CardView], list[DomainError]]:
        try:
            sid = Id.from_str(data.sprint_id)
        except ValueError:
            return Err([SprintNotFound()])

        uow = self.uow_factory()

        async with uow:
            sprint = await uow.sprints.get(sid)
            if sprint is None:
                return Err([SprintNotFound()])
            items = await uow.cards.list_for_sprint(sid)
        return Ok([CardView.from_card(c) for c in items])
