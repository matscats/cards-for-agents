from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from inscard.modules.board.internal.application.views import CardView


class UpdateCardStatusRequest(BaseModel):
    status: str


class UpdateCardStatusResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    sprint_id: str
    title: str
    context: str
    acceptance_criteria: list[str]
    technical_tasks: list[str]
    references: list[str]
    status: str
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_view(cls, view: CardView) -> UpdateCardStatusResponse:
        return cls.model_validate(view)
