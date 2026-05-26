from __future__ import annotations

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from inscard.modules.board.internal.application.ports.inbound.list_sprint_cards import (
    ListSprintCards,
    ListSprintCardsInput,
)
from inscard.modules.board.internal.domain.errors import SprintNotFound
from inscard.modules.board.internal.infrastructure.entrypoints.http.list_sprint_cards.schemas import (
    ListSprintCardsItem,
)
from inscard.modules.core.public import Err, Ok, error_response


def register(router: APIRouter, list_sprint_cards: ListSprintCards) -> None:
    @router.get("/sprints/{sprint_id}/cards", response_model=list[ListSprintCardsItem])
    async def handle(sprint_id: str) -> list[ListSprintCardsItem] | JSONResponse:
        match await list_sprint_cards.execute(ListSprintCardsInput(sprint_id=sprint_id)):
            case Ok(views):
                return [ListSprintCardsItem.from_view(v) for v in views]
            case Err([SprintNotFound()] as errors):
                return error_response(errors, status.HTTP_404_NOT_FOUND)
            case Err(errors):
                return error_response(errors, status.HTTP_422_UNPROCESSABLE_ENTITY)
