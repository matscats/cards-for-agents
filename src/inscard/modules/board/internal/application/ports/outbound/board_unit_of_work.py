from __future__ import annotations

from collections.abc import Callable
from typing import Protocol

from inscard.modules.board.internal.application.ports.outbound.repositories import (
    CardRepository,
    SprintRepository,
)
from inscard.modules.core.public import UnitOfWork


class BoardUnitOfWork(UnitOfWork, Protocol):
    """Transactional boundary for the board feature.

    Extends the core `UnitOfWork` with the repositories that participate in
    a board-scoped transaction. Use cases depend only on this protocol —
    they don't see the underlying session or the concrete implementation.
    """

    sprints: SprintRepository
    cards: CardRepository


BoardUnitOfWorkFactory = Callable[[], BoardUnitOfWork]
