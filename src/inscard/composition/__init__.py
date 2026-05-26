"""Composition root: the only place that knows the full object graph.

Per-feature wiring is delegated to sibling modules (`board.py`,
`billing.py`, …). `build_container` orchestrates them — adding a new
feature is one new module + one new call here.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from inscard.composition.board import BoardWiring, wire_board
from inscard.modules.core.public import create_schema, make_engine, make_session_factory


@dataclass(slots=True)
class Container:
    engine: AsyncEngine
    session_factory: async_sessionmaker[AsyncSession]
    board: BoardWiring


def default_database_url() -> str:
    return os.environ.get("INSCARD_DATABASE_URL", "sqlite+aiosqlite:///./inscard.db")


def build_container(database_url: str | None = None) -> Container:
    engine = make_engine(database_url or default_database_url())
    session_factory = make_session_factory(engine)
    return Container(
        engine=engine,
        session_factory=session_factory,
        board=wire_board(session_factory),
    )


async def init_schema(container: Container) -> None:
    await create_schema(container.engine)
