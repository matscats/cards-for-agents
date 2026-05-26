from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from inscard.modules.board.internal.domain.aggregates import Card
from inscard.modules.board.internal.infrastructure.orm.mappers import card_mapper as mapper
from inscard.modules.board.internal.infrastructure.orm.models.card_model import CardModel
from inscard.modules.core.public import Id


@dataclass(slots=True)
class SqlAlchemyCardRepository:
    session: AsyncSession

    async def add(self, card: Card) -> None:
        self.session.add(mapper.to_model(card))

    async def update(self, card: Card) -> None:
        await self.session.merge(mapper.to_model(card))

    async def get(self, card_id: Id) -> Card | None:
        model = await self.session.get(CardModel, str(card_id))
        return mapper.from_model(model) if model else None

    async def list_for_sprint(self, sprint_id: Id) -> list[Card]:
        stmt = select(CardModel).where(CardModel.sprint_id == str(sprint_id)).order_by(CardModel.created_at.asc())
        result = await self.session.execute(stmt)
        return [mapper.from_model(m) for m in result.scalars().all()]
