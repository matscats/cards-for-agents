from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from inscard.modules.board.internal.domain.aggregates import Card


@dataclass(frozen=True, slots=True)
class CardView:
    id: str
    sprint_id: str
    title: str
    context: str
    acceptance_criteria: list[str]
    technical_tasks: list[str]
    references: list[str]
    status: str
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_card(cls, card: Card) -> CardView:
        return cls(
            id=str(card.id),
            sprint_id=str(card.sprint_id),
            title=card.title,
            context=card.context,
            acceptance_criteria=list(card.acceptance_criteria),
            technical_tasks=list(card.technical_tasks),
            references=list(card.references),
            status=str(card.status),
            created_at=card.created_at,
            updated_at=card.updated_at,
        )
