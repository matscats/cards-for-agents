from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from inscard.modules.board.internal.domain.aggregates import Sprint


@dataclass(frozen=True, slots=True)
class SprintView:
    id: str
    name: str
    created_at: datetime

    @classmethod
    def from_sprint(cls, sprint: Sprint) -> SprintView:
        return cls(
            id=str(sprint.id),
            name=sprint.name,
            created_at=sprint.created_at,
        )
