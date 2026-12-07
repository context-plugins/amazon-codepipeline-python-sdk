from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RollbackStageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RollbackStageError:
    def map(self, status_code: int, content: bytes) -> RollbackStageErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


rollback_stage_error_mapper: Final[ErrorMapper[RollbackStageErrorBody]] = _RollbackStageError()
