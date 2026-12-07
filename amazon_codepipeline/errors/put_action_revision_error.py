from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutActionRevisionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutActionRevisionError:
    def map(self, status_code: int, content: bytes) -> PutActionRevisionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_action_revision_error_mapper: Final[ErrorMapper[PutActionRevisionErrorBody]] = _PutActionRevisionError()
