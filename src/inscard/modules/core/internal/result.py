from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Ok[T, E]:
    """Success branch of `Result`. See `Result` for usage."""

    value: T

    def fold[U](self, on_err: Callable[[E], U], on_ok: Callable[[T], U]) -> U:
        return on_ok(self.value)

    def map[U](self, f: Callable[[T], U]) -> Result[U, E]:
        return Ok(f(self.value))

    def map_err[F](self, f: Callable[[E], F]) -> Result[T, F]:
        return Ok(self.value)

    def unwrap_or(self, default: T) -> T:
        return self.value

    @property
    def is_ok(self) -> bool:
        return True

    @property
    def is_err(self) -> bool:
        return False


@dataclass(frozen=True, slots=True)
class Err[T, E]:
    """Failure branch of `Result`. See `Result` for usage."""

    error: E

    def fold[U](self, on_err: Callable[[E], U], on_ok: Callable[[T], U]) -> U:
        return on_err(self.error)

    def map[U](self, f: Callable[[T], U]) -> Result[U, E]:
        return Err(self.error)

    def map_err[F](self, f: Callable[[E], F]) -> Result[T, F]:
        return Err(f(self.error))

    def unwrap_or(self, default: T) -> T:
        return default

    @property
    def is_ok(self) -> bool:
        return False

    @property
    def is_err(self) -> bool:
        return True


type Result[T, E] = Ok[T, E] | Err[T, E]
"""Sum type for fallible operations.

Branch with pattern matching — the type checker sees the union as
exhaustive, so functions returning `Result` don't need a fallback case:

    match result:
        case Ok(value): ...
        case Err(error): ...

Or transform without branching: `fold`, `map`, `map_err`, `unwrap_or`.
"""
