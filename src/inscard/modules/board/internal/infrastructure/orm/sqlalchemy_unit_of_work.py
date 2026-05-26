from __future__ import annotations

from typing import Self

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from inscard.modules.board.internal.infrastructure.orm.repositories import (
    SqlAlchemyCardRepository,
    SqlAlchemySprintRepository,
)
from inscard.modules.core.public import SqlAlchemyUnitOfWork


class SqlAlchemyBoardUnitOfWork:
    """Concrete board UoW: shares a single AsyncSession across its repositories
    and the generic transactional behavior of `SqlAlchemyUnitOfWork`.
    """

    sprints: SqlAlchemySprintRepository
    cards: SqlAlchemyCardRepository

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory
        self._tx: SqlAlchemyUnitOfWork | None = None

    async def __aenter__(self) -> Self:
        session = self._session_factory()
        self._tx = SqlAlchemyUnitOfWork(session)
        await self._tx.__aenter__()
        self.sprints = SqlAlchemySprintRepository(session)
        self.cards = SqlAlchemyCardRepository(session)
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        assert self._tx is not None
        await self._tx.__aexit__(exc_type, exc, tb)
        self._tx = None

    async def commit(self) -> None:
        assert self._tx is not None
        await self._tx.commit()

    async def rollback(self) -> None:
        assert self._tx is not None
        await self._tx.rollback()
