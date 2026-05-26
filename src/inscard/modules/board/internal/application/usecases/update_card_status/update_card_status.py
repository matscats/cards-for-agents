from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.inbound.update_card_status import (
    UpdateCardStatusInput,
)
from inscard.modules.board.internal.application.ports.outbound import BoardUnitOfWorkFactory
from inscard.modules.board.internal.application.views import CardView
from inscard.modules.board.internal.domain.errors import CardNotFound, InvalidCardStatus
from inscard.modules.board.internal.domain.value_objects import CardStatus
from inscard.modules.core.public import DomainError, Err, Id, Ok, Result


@dataclass(slots=True)
class UpdateCardStatus:
    uow_factory: BoardUnitOfWorkFactory

    async def execute(self, data: UpdateCardStatusInput) -> Result[CardView, list[DomainError]]:
        try:
            cid = Id.from_str(data.card_id)
        except ValueError:
            return Err([CardNotFound()])

        try:
            new_status = CardStatus(data.status)
        except ValueError:
            return Err([InvalidCardStatus()])

        uow = self.uow_factory()

        async with uow:
            card = await uow.cards.get(cid)
            if card is None:
                return Err([CardNotFound()])

            updated = card.change_status(new_status)
            if updated is not card:
                await uow.cards.update(updated)
                await uow.commit()
        return Ok(CardView.from_card(updated))
