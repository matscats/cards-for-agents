from __future__ import annotations

import uuid
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Id:
    """UUID-backed identifier shared by all aggregates."""

    value: str

    @classmethod
    def new(cls) -> Id:
        return cls(value=str(uuid.uuid4()))

    @classmethod
    def from_str(cls, raw: str) -> Id:
        return cls(value=str(uuid.UUID(raw)))

    def __str__(self) -> str:
        return self.value
