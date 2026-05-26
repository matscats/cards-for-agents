"""Public API of the `board` package.

Other packages MUST go through this module and depend only on the `BoardClient`
Protocol. The concrete implementation is wired by `make_board` in the
composition root. Anything under `inscard.modules.board.internal.*` is private.
"""

from inscard.modules.board.internal.application.ports.inbound.create_card import CreateCardInput
from inscard.modules.board.internal.application.ports.inbound.create_sprint import CreateSprintInput
from inscard.modules.board.internal.application.ports.inbound.get_card import GetCardInput
from inscard.modules.board.internal.application.ports.inbound.list_sprint_cards import (
    ListSprintCardsInput,
)
from inscard.modules.board.internal.application.ports.inbound.update_card_status import (
    UpdateCardStatusInput,
)
from inscard.modules.board.internal.application.views import CardView, SprintView
from inscard.modules.board.internal.infrastructure.entrypoints.http.router import (
    build_router as build_http_router,
)
from inscard.modules.board.internal.infrastructure.entrypoints.mcp.tools import (
    register_board_tools,
)

# Side-effect: ensure board ORM models register on the shared Base.metadata.
from inscard.modules.board.internal.infrastructure.orm import models as _models  # noqa: F401
from inscard.modules.board.public.client import BoardClient

__all__ = [
    "BoardClient",
    "CardView",
    "CreateCardInput",
    "CreateSprintInput",
    "GetCardInput",
    "ListSprintCardsInput",
    "SprintView",
    "UpdateCardStatusInput",
    "build_http_router",
    "register_board_tools",
]
