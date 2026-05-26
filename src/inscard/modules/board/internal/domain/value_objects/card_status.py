from __future__ import annotations

from enum import StrEnum


class CardStatus(StrEnum):
    BACKLOG = "backlog"
    IN_PROGRESS = "in_progress"
    DONE = "done"
