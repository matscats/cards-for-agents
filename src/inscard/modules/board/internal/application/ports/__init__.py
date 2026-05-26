"""Driving (inbound) and driven (outbound) ports of the board application.

- `inbound/`: contracts that entrypoints CALL — one file per use case
  (Input dataclass + Protocol). No aggregate facade: each entrypoint
  receives only the port(s) it actually uses (ISP).
- `outbound/`: contracts that use cases DEPEND ON — `BoardUnitOfWork`,
  `BoardUnitOfWorkFactory`, and repositories. Adapters in
  `infrastructure/` implement these.
"""

from inscard.modules.board.internal.application.ports.outbound import (
    BoardUnitOfWork,
    BoardUnitOfWorkFactory,
    CardRepository,
    SprintRepository,
)

__all__ = [
    "BoardUnitOfWork",
    "BoardUnitOfWorkFactory",
    "CardRepository",
    "SprintRepository",
]
