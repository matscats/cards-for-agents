from __future__ import annotations

from fastapi.responses import JSONResponse
from pydantic import BaseModel

from inscard.modules.core.internal.domain.errors import DomainError


class ErrorItem(BaseModel):
    code: str
    message: str

    @classmethod
    def from_error(cls, error: DomainError) -> ErrorItem:
        return cls(code=error.code, message=error.message)


class ErrorResponse(BaseModel):
    errors: list[ErrorItem]

    @classmethod
    def from_errors(cls, errors: list[DomainError]) -> ErrorResponse:
        return cls(errors=[ErrorItem.from_error(e) for e in errors])


def error_response(errors: list[DomainError], status_code: int) -> JSONResponse:
    """Low-level helper: build a JSONResponse from domain errors with an
    explicit HTTP status code. Each entrypoint decides its own mapping —
    do NOT add heuristics here.
    """
    return JSONResponse(
        status_code=status_code,
        content=ErrorResponse.from_errors(errors).model_dump(),
    )
