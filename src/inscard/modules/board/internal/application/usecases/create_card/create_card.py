from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.inbound.create_card import CreateCardInput
from inscard.modules.board.internal.application.ports.outbound import BoardUnitOfWorkFactory
from inscard.modules.board.internal.application.views import CardView
from inscard.modules.board.internal.domain.aggregates import Card
from inscard.modules.board.internal.domain.errors import SprintNotFound
from inscard.modules.core.public import DomainError, Err, Id, Ok, Result


@dataclass(slots=True)
class CreateCard:
    uow_factory: BoardUnitOfWorkFactory

    async def execute(self, data: CreateCardInput) -> Result[CardView, list[DomainError]]:
        try:
            sprint_id = Id.from_str(data.sprint_id)
        except ValueError:
            return Err([SprintNotFound()])

        uow = self.uow_factory()

        async with uow:
            sprint = await uow.sprints.get(sprint_id)
            if sprint is None:
                return Err([SprintNotFound()])

            match Card.create(
                sprint_id=sprint_id,
                title=data.title,
                context=data.context,
                acceptance_criteria=data.acceptance_criteria,
                technical_tasks=data.technical_tasks,
                references=data.references,
            ):
                case Err() as failure:
                    return failure
                case Ok(card):
                    await uow.cards.add(card)
                    await uow.commit()
                    return Ok(CardView.from_card(card))
