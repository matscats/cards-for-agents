from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DomainError:
    code: str
    message: str


@dataclass(frozen=True, slots=True)
class NotFoundError(DomainError):
    """Marker base for aggregate-not-found errors. HTTP adapters map this to 404."""
