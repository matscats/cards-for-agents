from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from inscard.modules.board.internal.application.views import CardView
from inscard.modules.core.public import DomainError, Result


@dataclass(frozen=True, slots=True)
class GetCardInput:
    card_id: str


class GetCard(Protocol):
    async def execute(self, data: GetCardInput) -> Result[CardView, list[DomainError]]: ...
