from __future__ import annotations

from fastapi import APIRouter

from inscard.modules.board.internal.application.ports.inbound.list_sprints import ListSprints
from inscard.modules.board.internal.infrastructure.entrypoints.http.list_sprints.schemas import (
    ListSprintsItem,
)


def register(router: APIRouter, list_sprints: ListSprints) -> None:
    @router.get("/sprints", response_model=list[ListSprintsItem])
    async def handle() -> list[ListSprintsItem]:
        views = await list_sprints.execute()
        return [ListSprintsItem.from_view(v) for v in views]
