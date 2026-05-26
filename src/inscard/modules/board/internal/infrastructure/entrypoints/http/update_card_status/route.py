from __future__ import annotations

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from inscard.modules.board.internal.application.ports.inbound.update_card_status import (
    UpdateCardStatus,
    UpdateCardStatusInput,
)
from inscard.modules.board.internal.domain.errors import CardNotFound
from inscard.modules.board.internal.infrastructure.entrypoints.http.update_card_status.schemas import (
    UpdateCardStatusRequest,
    UpdateCardStatusResponse,
)
from inscard.modules.core.public import Err, Ok, error_response


def register(router: APIRouter, update_card_status: UpdateCardStatus) -> None:
    @router.patch("/cards/{card_id}/status", response_model=UpdateCardStatusResponse)
    async def handle(card_id: str, body: UpdateCardStatusRequest) -> UpdateCardStatusResponse | JSONResponse:
        match await update_card_status.execute(UpdateCardStatusInput(card_id=card_id, status=body.status)):
            case Ok(view):
                return UpdateCardStatusResponse.from_view(view)
            case Err([CardNotFound()] as errors):
                return error_response(errors, status.HTTP_404_NOT_FOUND)
            case Err(errors):
                return error_response(errors, status.HTTP_422_UNPROCESSABLE_ENTITY)
