from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPipelineExecution2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPipelineExecution2Error:
    def map(self, status_code: int, content: bytes) -> GetPipelineExecution2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pipeline_execution2_error_mapper: Final[ErrorMapper[GetPipelineExecution2ErrorBody]] = _GetPipelineExecution2Error()
