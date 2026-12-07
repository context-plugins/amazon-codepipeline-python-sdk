from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcknowledgeJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcknowledgeJobError:
    def map(self, status_code: int, content: bytes) -> AcknowledgeJobErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


acknowledge_job_error_mapper: Final[ErrorMapper[AcknowledgeJobErrorBody]] = _AcknowledgeJobError()
