from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from inscard.modules.board.internal.application.views import CardView
from inscard.modules.core.public import DomainError, Result


@dataclass(frozen=True, slots=True)
class ListSprintCardsInput:
    sprint_id: str


class ListSprintCards(Protocol):
    async def execute(self, data: ListSprintCardsInput) -> Result[list[CardView], list[DomainError]]: ...
