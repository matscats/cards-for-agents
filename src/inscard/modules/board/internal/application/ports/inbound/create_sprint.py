from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from inscard.modules.board.internal.application.views import SprintView
from inscard.modules.core.public import DomainError, Result


@dataclass(frozen=True, slots=True)
class CreateSprintInput:
    name: str


class CreateSprint(Protocol):
    async def execute(self, data: CreateSprintInput) -> Result[SprintView, list[DomainError]]: ...
