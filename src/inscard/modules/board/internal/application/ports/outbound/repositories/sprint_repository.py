from __future__ import annotations

from typing import Protocol

from inscard.modules.board.internal.domain.aggregates import Sprint
from inscard.modules.core.public import Id


class SprintRepository(Protocol):
    async def add(self, sprint: Sprint) -> None: ...
    async def get(self, sprint_id: Id) -> Sprint | None: ...
    async def list_all(self) -> list[Sprint]: ...
