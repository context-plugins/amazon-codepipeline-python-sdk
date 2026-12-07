from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePipeline2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePipeline2Error:
    def map(self, status_code: int, content: bytes) -> UpdatePipeline2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pipeline2_error_mapper: Final[ErrorMapper[UpdatePipeline2ErrorBody]] = _UpdatePipeline2Error()
