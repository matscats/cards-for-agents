from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from inscard.modules.board.internal.domain.aggregates import Sprint
from inscard.modules.board.internal.infrastructure.orm.mappers import sprint_mapper as mapper
from inscard.modules.board.internal.infrastructure.orm.models.sprint_model import SprintModel
from inscard.modules.core.public import Id


@dataclass(slots=True)
class SqlAlchemySprintRepository:
    session: AsyncSession

    async def add(self, sprint: Sprint) -> None:
        self.session.add(mapper.to_model(sprint))

    async def get(self, sprint_id: Id) -> Sprint | None:
        model = await self.session.get(SprintModel, str(sprint_id))
        return mapper.from_model(model) if model else None

    async def list_all(self) -> list[Sprint]:
        stmt = select(SprintModel).order_by(SprintModel.created_at.desc())
        result = await self.session.execute(stmt)
        return [mapper.from_model(m) for m in result.scalars().all()]
