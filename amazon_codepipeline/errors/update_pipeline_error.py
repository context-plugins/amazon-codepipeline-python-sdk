from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePipelineErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePipelineError:
    def map(self, status_code: int, content: bytes) -> UpdatePipelineErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pipeline_error_mapper: Final[ErrorMapper[UpdatePipelineErrorBody]] = _UpdatePipelineError()
