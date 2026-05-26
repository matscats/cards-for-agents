from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.inbound.get_card import GetCardInput
from inscard.modules.board.internal.application.ports.outbound import BoardUnitOfWorkFactory
from inscard.modules.board.internal.application.views import CardView
from inscard.modules.board.internal.domain.errors import CardNotFound
from inscard.modules.core.public import DomainError, Err, Id, Ok, Result


@dataclass(slots=True)
class GetCard:
    uow_factory: BoardUnitOfWorkFactory

    async def execute(self, data: GetCardInput) -> Result[CardView, list[DomainError]]:
        try:
            cid = Id.from_str(data.card_id)
        except ValueError:
            return Err([CardNotFound()])

        uow = self.uow_factory()

        async with uow:
            card = await uow.cards.get(cid)
        if card is None:
            return Err([CardNotFound()])
        return Ok(CardView.from_card(card))
