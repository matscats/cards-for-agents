from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from inscard.modules.board.internal.application.views import CardView


class CreateCardRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    context: str = Field(min_length=1)
    acceptance_criteria: list[str] = Field(default_factory=list)
    technical_tasks: list[str] = Field(default_factory=list)
    references: list[str] = Field(default_factory=list)


class CreateCardResponse(BaseModel):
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
    def from_view(cls, view: CardView) -> CreateCardResponse:
        return cls.model_validate(view)
