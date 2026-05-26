from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from inscard.modules.board.internal.application.views import SprintView


class ListSprintsItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    created_at: datetime

    @classmethod
    def from_view(cls, view: SprintView) -> ListSprintsItem:
        return cls.model_validate(view)
