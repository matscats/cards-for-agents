"""Wiring for the `board` feature.

Owns every import from `board.internal.*` — composition is the only caller
allowed to reach past `board.public`. Each new feature gets its own sibling
module (`composition/<feature>.py`) exposing a `wire_<feature>(...)`
function. The root `build_container` assembles them.
"""

from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from inscard.modules.board.internal.application.ports.inbound import (
    CreateCard,
    CreateSprint,
    GetCard,
    ListSprintCards,
    ListSprints,
    UpdateCardStatus,
)
from inscard.modules.board.internal.application.usecases import (
    CreateCard as CreateCardImpl,
)
from inscard.modules.board.internal.application.usecases import (
    CreateSprint as CreateSprintImpl,
)
from inscard.modules.board.internal.application.usecases import (
    GetCard as GetCardImpl,
)
from inscard.modules.board.internal.application.usecases import (
    ListSprintCards as ListSprintCardsImpl,
)
from inscard.modules.board.internal.application.usecases import (
    ListSprints as ListSprintsImpl,
)
from inscard.modules.board.internal.application.usecases import (
    UpdateCardStatus as UpdateCardStatusImpl,
)
from inscard.modules.board.internal.facade import BoardFacade
from inscard.modules.board.internal.infrastructure.orm.sqlalchemy_unit_of_work import (
    SqlAlchemyBoardUnitOfWork,
)
from inscard.modules.board.public.client import BoardClient


@dataclass(slots=True)
class BoardUseCases:
    create_card: CreateCard
    create_sprint: CreateSprint
    get_card: GetCard
    list_sprint_cards: ListSprintCards
    list_sprints: ListSprints
    update_card_status: UpdateCardStatus


@dataclass(slots=True)
class BoardWiring:
    """What `board` exposes to the composition root after wiring."""

    client: BoardClient
    use_cases: BoardUseCases


def wire_board(session_factory: async_sessionmaker[AsyncSession]) -> BoardWiring:
    def uow_factory():
        return SqlAlchemyBoardUnitOfWork(session_factory)

    use_cases = BoardUseCases(
        create_card=CreateCardImpl(uow_factory=uow_factory),
        create_sprint=CreateSprintImpl(uow_factory=uow_factory),
        get_card=GetCardImpl(uow_factory=uow_factory),
        list_sprint_cards=ListSprintCardsImpl(uow_factory=uow_factory),
        list_sprints=ListSprintsImpl(uow_factory=uow_factory),
        update_card_status=UpdateCardStatusImpl(uow_factory=uow_factory),
    )
    client: BoardClient = BoardFacade(
        create_card_uc=use_cases.create_card,
        create_sprint_uc=use_cases.create_sprint,
        get_card_uc=use_cases.get_card,
        list_sprint_cards_uc=use_cases.list_sprint_cards,
        list_sprints_uc=use_cases.list_sprints,
        update_card_status_uc=use_cases.update_card_status,
    )
    return BoardWiring(client=client, use_cases=use_cases)
