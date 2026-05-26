from __future__ import annotations

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from inscard.modules.board.internal.application.ports.inbound.create_sprint import (
    CreateSprint,
    CreateSprintInput,
)
from inscard.modules.board.internal.infrastructure.entrypoints.http.create_sprint.schemas import (
    CreateSprintRequest,
    CreateSprintResponse,
)
from inscard.modules.core.public import Err, Ok, error_response


def register(router: APIRouter, create_sprint: CreateSprint) -> None:
    @router.post("/sprints", response_model=CreateSprintResponse, status_code=status.HTTP_201_CREATED)
    async def handle(body: CreateSprintRequest) -> CreateSprintResponse | JSONResponse:
        match await create_sprint.execute(CreateSprintInput(name=body.name)):
            case Ok(view):
                return CreateSprintResponse.from_view(view)
            case Err(errors):
                return error_response(errors, status.HTTP_422_UNPROCESSABLE_ENTITY)
