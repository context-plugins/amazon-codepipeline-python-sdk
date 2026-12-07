from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartPipelineExecution2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartPipelineExecution2Error:
    def map(self, status_code: int, content: bytes) -> StartPipelineExecution2ErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_pipeline_execution2_error_mapper: Final[
    ErrorMapper[StartPipelineExecution2ErrorBody]
] = _StartPipelineExecution2Error()
