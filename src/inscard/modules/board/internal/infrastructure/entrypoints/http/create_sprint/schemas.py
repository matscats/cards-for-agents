from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from inscard.modules.board.internal.application.views import SprintView


class CreateSprintRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)


class CreateSprintResponse(BaseModel):
    id: str
    name: str
    created_at: datetime

    @classmethod
    def from_view(cls, view: SprintView) -> CreateSprintResponse:
        return cls(id=view.id, name=view.name, created_at=view.created_at)
