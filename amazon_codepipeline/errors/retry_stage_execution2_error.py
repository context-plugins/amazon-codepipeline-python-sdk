from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetryStageExecution2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetryStageExecution2Error:
    def map(self, status_code: int, content: bytes) -> RetryStageExecution2ErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retry_stage_execution2_error_mapper: Final[ErrorMapper[RetryStageExecution2ErrorBody]] = _RetryStageExecution2Error()
