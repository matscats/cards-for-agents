from __future__ import annotations

from inscard.modules.board.internal.domain.aggregates import Sprint
from inscard.modules.board.internal.infrastructure.orm.models.sprint_model import SprintModel
from inscard.modules.core.public import Id


def to_model(sprint: Sprint) -> SprintModel:
    return SprintModel(
        id=str(sprint.id),
        name=sprint.name,
        created_at=sprint.created_at,
    )


def from_model(model: SprintModel) -> Sprint:
    return Sprint(
        id=Id(value=model.id),
        name=model.name,
        created_at=model.created_at,
    )
