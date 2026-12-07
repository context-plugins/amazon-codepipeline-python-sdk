from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetryStageExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetryStageExecutionError:
    def map(self, status_code: int, content: bytes) -> RetryStageExecutionErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retry_stage_execution_error_mapper: Final[ErrorMapper[RetryStageExecutionErrorBody]] = _RetryStageExecutionError()
