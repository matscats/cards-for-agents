from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import UTC, datetime

from inscard.modules.board.internal.domain.errors import (
    CardContextRequired,
    CardTitleRequired,
    CardTitleTooLong,
)
from inscard.modules.board.internal.domain.value_objects import CardStatus
from inscard.modules.core.public import DomainError, Err, Id, Ok, Result

_TITLE_MAX = 200


@dataclass(frozen=True, slots=True)
class Card:
    id: Id
    sprint_id: Id
    title: str
    context: str
    acceptance_criteria: tuple[str, ...]
    technical_tasks: tuple[str, ...]
    references: tuple[str, ...]
    status: CardStatus
    created_at: datetime
    updated_at: datetime

    @classmethod
    def create(
        cls,
        *,
        sprint_id: Id,
        title: str,
        context: str,
        acceptance_criteria: list[str] | None = None,
        technical_tasks: list[str] | None = None,
        references: list[str] | None = None,
    ) -> Result[Card, list[DomainError]]:
        errors: list[DomainError] = []
        title_clean = title.strip()
        context_clean = context.strip()

        if not title_clean:
            errors.append(CardTitleRequired())
        elif len(title_clean) > _TITLE_MAX:
            errors.append(CardTitleTooLong())
        if not context_clean:
            errors.append(CardContextRequired())

        if errors:
            return Err(errors)

        now = datetime.now(UTC)
        return Ok(
            cls(
                id=Id.new(),
                sprint_id=sprint_id,
                title=title_clean,
                context=context_clean,
                acceptance_criteria=tuple(_clean_lines(acceptance_criteria)),
                technical_tasks=tuple(_clean_lines(technical_tasks)),
                references=tuple(_clean_lines(references)),
                status=CardStatus.BACKLOG,
                created_at=now,
                updated_at=now,
            )
        )

    def change_status(self, new_status: CardStatus) -> Card:
        if self.status == new_status:
            return self
        return replace(self, status=new_status, updated_at=datetime.now(UTC))


def _clean_lines(items: list[str] | None) -> list[str]:
    if not items:
        return []
    return [s.strip() for s in items if s and s.strip()]
