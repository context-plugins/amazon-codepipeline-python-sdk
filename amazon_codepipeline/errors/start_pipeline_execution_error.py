from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartPipelineExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartPipelineExecutionError:
    def map(self, status_code: int, content: bytes) -> StartPipelineExecutionErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_pipeline_execution_error_mapper: Final[
    ErrorMapper[StartPipelineExecutionErrorBody]
] = _StartPipelineExecutionError()
