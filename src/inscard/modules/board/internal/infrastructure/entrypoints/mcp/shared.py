from __future__ import annotations

from dataclasses import asdict
from typing import Any

from inscard.modules.board.internal.application.views import CardView, SprintView
from inscard.modules.core.public import DomainError


def sprint_view_to_dict(v: SprintView) -> dict[str, Any]:
    d = asdict(v)
    d["created_at"] = v.created_at.isoformat()
    return d


def card_view_to_dict(v: CardView) -> dict[str, Any]:
    d = asdict(v)
    d["created_at"] = v.created_at.isoformat()
    d["updated_at"] = v.updated_at.isoformat()
    return d


def errors_to_dict(errors: list[DomainError]) -> dict[str, Any]:
    return {"errors": [{"code": e.code, "message": e.message} for e in errors]}
