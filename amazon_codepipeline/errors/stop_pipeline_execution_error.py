from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopPipelineExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopPipelineExecutionError:
    def map(self, status_code: int, content: bytes) -> StopPipelineExecutionErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_pipeline_execution_error_mapper: Final[ErrorMapper[StopPipelineExecutionErrorBody]] = _StopPipelineExecutionError()
