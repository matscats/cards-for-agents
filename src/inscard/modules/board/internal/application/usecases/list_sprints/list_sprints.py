from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.board.internal.application.ports.outbound import BoardUnitOfWorkFactory
from inscard.modules.board.internal.application.views import SprintView


@dataclass(slots=True)
class ListSprints:
    uow_factory: BoardUnitOfWorkFactory

    async def execute(self) -> list[SprintView]:
        uow = self.uow_factory()
        async with uow:
            items = await uow.sprints.list_all()
        return [SprintView.from_sprint(s) for s in items]
