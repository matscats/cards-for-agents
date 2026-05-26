"""Public API of the `core` package.

Other packages MUST import shared kernel types from here, never from
`inscard.modules.core.internal.*`. Anything not re-exported here is private.
"""

from inscard.modules.core.internal.application.unit_of_work import UnitOfWork
from inscard.modules.core.internal.domain.errors import DomainError, NotFoundError
from inscard.modules.core.internal.domain.value_objects import Id
from inscard.modules.core.internal.infrastructure.http.error_response import (
    ErrorItem,
    ErrorResponse,
    error_response,
)
from inscard.modules.core.internal.infrastructure.sqlalchemy.base import Base
from inscard.modules.core.internal.infrastructure.sqlalchemy.engine import (
    create_schema,
    make_engine,
    make_session_factory,
)
from inscard.modules.core.internal.infrastructure.sqlalchemy.unit_of_work import (
    SqlAlchemyUnitOfWork,
)
from inscard.modules.core.internal.result import Err, Ok, Result

__all__ = [
    "Base",
    "DomainError",
    "Err",
    "ErrorItem",
    "ErrorResponse",
    "Id",
    "NotFoundError",
    "Ok",
    "Result",
    "SqlAlchemyUnitOfWork",
    "UnitOfWork",
    "create_schema",
    "error_response",
    "make_engine",
    "make_session_factory",
]
