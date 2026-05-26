from __future__ import annotations

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import NullPool

from inscard.modules.core.internal.infrastructure.sqlalchemy.base import Base


def make_engine(database_url: str) -> AsyncEngine:
    # NullPool: no connection pooling. For SQLite/aiosqlite the pool gives
    # no real win and its live connections are what trip server teardown
    # under cancel scopes (Ctrl+C). For Postgres/MySQL in prod, swap to
    # the default QueuePool here.
    return create_async_engine(database_url, future=True, poolclass=NullPool)


def make_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def create_schema(engine: AsyncEngine) -> None:
    """Create all tables registered on `Base.metadata`.

    Features must ensure their ORM modules are imported (typically as a
    side effect of importing their `public` module) before this is called.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
