from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from inscard.modules.board.internal.application.views import CardView
from inscard.modules.core.public import DomainError, Result


@dataclass(frozen=True, slots=True)
class CreateCardInput:
    sprint_id: str
    title: str
    context: str
    acceptance_criteria: list[str] = field(default_factory=list)
    technical_tasks: list[str] = field(default_factory=list)
    references: list[str] = field(default_factory=list)


class CreateCard(Protocol):
    async def execute(self, data: CreateCardInput) -> Result[CardView, list[DomainError]]: ...
