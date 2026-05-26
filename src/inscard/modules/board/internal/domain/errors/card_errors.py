from __future__ import annotations

from dataclasses import dataclass

from inscard.modules.core.public import DomainError, NotFoundError


@dataclass(frozen=True, slots=True)
class CardTitleRequired(DomainError):
    code: str = "card.title_required"
    message: str = "Card title must not be empty."


@dataclass(frozen=True, slots=True)
class CardTitleTooLong(DomainError):
    code: str = "card.title_too_long"
    message: str = "Card title must be at most 200 characters."


@dataclass(frozen=True, slots=True)
class CardContextRequired(DomainError):
    code: str = "card.context_required"
    message: str = "Card context must not be empty."


@dataclass(frozen=True, slots=True)
class InvalidCardStatus(DomainError):
    code: str = "card.invalid_status"
    message: str = "Card status is invalid."


@dataclass(frozen=True, slots=True)
class CardNotFound(NotFoundError):
    code: str = "card.not_found"
    message: str = "Card not found."
