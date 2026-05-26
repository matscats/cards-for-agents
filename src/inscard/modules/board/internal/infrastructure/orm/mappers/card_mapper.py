from __future__ import annotations

from inscard.modules.board.internal.domain.aggregates import Card
from inscard.modules.board.internal.domain.value_objects import CardStatus
from inscard.modules.board.internal.infrastructure.orm.models.card_model import CardModel
from inscard.modules.core.public import Id


def to_model(card: Card) -> CardModel:
    return CardModel(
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


def from_model(model: CardModel) -> Card:
    return Card(
        id=Id(value=model.id),
        sprint_id=Id(value=model.sprint_id),
        title=model.title,
        context=model.context,
        acceptance_criteria=tuple(model.acceptance_criteria or []),
        technical_tasks=tuple(model.technical_tasks or []),
        references=tuple(model.references or []),
        status=CardStatus(model.status),
        created_at=model.created_at,
        updated_at=model.updated_at,
    )
