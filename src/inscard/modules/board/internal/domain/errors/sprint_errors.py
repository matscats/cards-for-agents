from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.core.public import DomainError, NotFoundError


@dataclass(frozen=True, slots=True)
class SprintNameRequired(DomainError):
    code: str = "sprint.name_required"
    message: str = "Sprint name must not be empty."


@dataclass(frozen=True, slots=True)
class SprintNameTooLong(DomainError):
    code: str = "sprint.name_too_long"
    message: str = "Sprint name must be at most 120 characters."


@dataclass(frozen=True, slots=True)
class SprintNotFound(NotFoundError):
    code: str = "sprint.not_found"
    message: str = "Sprint not found."
