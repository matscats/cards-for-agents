from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.inbound.create_sprint import CreateSprintInput
from inscard.modules.board.internal.application.ports.outbound import BoardUnitOfWorkFactory
from inscard.modules.board.internal.application.views import SprintView
from inscard.modules.board.internal.domain.aggregates import Sprint
from inscard.modules.core.public import DomainError, Err, Ok, Result


@dataclass(slots=True)
class CreateSprint:
    uow_factory: BoardUnitOfWorkFactory

    async def execute(self, data: CreateSprintInput) -> Result[SprintView, list[DomainError]]:
        match Sprint.create(name=data.name):
            case Err() as failure:
                return failure
            case Ok(sprint):
                uow = self.uow_factory()
                async with uow:
                    await uow.sprints.add(sprint)
                    await uow.commit()
                return Ok(SprintView.from_sprint(sprint))
