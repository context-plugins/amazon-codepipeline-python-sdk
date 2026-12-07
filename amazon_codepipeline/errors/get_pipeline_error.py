from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPipelineErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPipelineError:
    def map(self, status_code: int, content: bytes) -> GetPipelineErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pipeline_error_mapper: Final[ErrorMapper[GetPipelineErrorBody]] = _GetPipelineError()
