from __future__ import annotations

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from inscard.modules.board.internal.application.ports.inbound.get_card import GetCard, GetCardInput
from inscard.modules.board.internal.domain.errors import CardNotFound
from inscard.modules.board.internal.infrastructure.entrypoints.http.get_card.schemas import (
    GetCardResponse,
)
from inscard.modules.core.public import Err, Ok, error_response


def register(router: APIRouter, get_card: GetCard) -> None:
    @router.get("/cards/{card_id}", response_model=GetCardResponse)
    async def handle(card_id: str) -> GetCardResponse | JSONResponse:
        match await get_card.execute(GetCardInput(card_id=card_id)):
            case Ok(view):
                return GetCardResponse.from_view(view)
            case Err([CardNotFound()] as errors):
                return error_response(errors, status.HTTP_404_NOT_FOUND)
            case Err(errors):
                return error_response(errors, status.HTTP_422_UNPROCESSABLE_ENTITY)
