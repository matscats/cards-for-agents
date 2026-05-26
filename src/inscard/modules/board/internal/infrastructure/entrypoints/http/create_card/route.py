from __future__ import annotations

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from inscard.modules.board.internal.application.ports.inbound.create_card import (
    CreateCard,
    CreateCardInput,
)
from inscard.modules.board.internal.domain.errors import SprintNotFound
from inscard.modules.board.internal.infrastructure.entrypoints.http.create_card.schemas import (
    CreateCardRequest,
    CreateCardResponse,
)
from inscard.modules.core.public import Err, Ok, error_response


def register(router: APIRouter, create_card: CreateCard) -> None:
    @router.post(
        "/sprints/{sprint_id}/cards",
        response_model=CreateCardResponse,
        status_code=status.HTTP_201_CREATED,
    )
    async def handle(sprint_id: str, body: CreateCardRequest) -> CreateCardResponse | JSONResponse:
        match await create_card.execute(
            CreateCardInput(
                sprint_id=sprint_id,
                title=body.title,
                context=body.context,
                acceptance_criteria=body.acceptance_criteria,
                technical_tasks=body.technical_tasks,
                references=body.references,
            )
        ):
            case Ok(view):
                return CreateCardResponse.from_view(view)
            case Err([SprintNotFound()] as errors):
                return error_response(errors, status.HTTP_404_NOT_FOUND)
            case Err(errors):
                return error_response(errors, status.HTTP_422_UNPROCESSABLE_ENTITY)
