from __future__ import annotations

from typing import Protocol

from inscard.modules.board.internal.application.views import SprintView


class ListSprints(Protocol):
    async def execute(self) -> list[SprintView]: ...
