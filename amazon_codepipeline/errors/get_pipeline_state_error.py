from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPipelineStateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPipelineStateError:
    def map(self, status_code: int, content: bytes) -> GetPipelineStateErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pipeline_state_error_mapper: Final[ErrorMapper[GetPipelineStateErrorBody]] = _GetPipelineStateError()
