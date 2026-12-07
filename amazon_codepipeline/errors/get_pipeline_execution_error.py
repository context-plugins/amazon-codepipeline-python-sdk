from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPipelineExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPipelineExecutionError:
    def map(self, status_code: int, content: bytes) -> GetPipelineExecutionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pipeline_execution_error_mapper: Final[ErrorMapper[GetPipelineExecutionErrorBody]] = _GetPipelineExecutionError()
