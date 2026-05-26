from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import UTC, datetime

from inscard.modules.board.internal.domain.errors import SprintNameRequired, SprintNameTooLong
from inscard.modules.core.public import DomainError, Err, Id, Ok, Result

_NAME_MAX = 120


@dataclass(frozen=True, slots=True)
class Sprint:
    id: Id
    name: str
    created_at: datetime

    @classmethod
    def create(cls, *, name: str) -> Result[Sprint, list[DomainError]]:
        errors: list[DomainError] = []
        cleaned = name.strip()
        if not cleaned:
            errors.append(SprintNameRequired())
        elif len(cleaned) > _NAME_MAX:
            errors.append(SprintNameTooLong())
        if errors:
            return Err(errors)
        return Ok(cls(id=Id.new(), name=cleaned, created_at=datetime.now(UTC)))

    def rename(self, name: str) -> Result[Sprint, list[DomainError]]:
        errors: list[DomainError] = []
        cleaned = name.strip()
        if not cleaned:
            errors.append(SprintNameRequired())
        elif len(cleaned) > _NAME_MAX:
            errors.append(SprintNameTooLong())
        if errors:
            return Err(errors)
        return Ok(replace(self, name=cleaned))
