from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from inscard.modules.board.internal.application.views import CardView
from inscard.modules.core.public import DomainError, Result


@dataclass(frozen=True, slots=True)
class UpdateCardStatusInput:
    card_id: str
    status: str


class UpdateCardStatus(Protocol):
    async def execute(self, data: UpdateCardStatusInput) -> Result[CardView, list[DomainError]]: ...
