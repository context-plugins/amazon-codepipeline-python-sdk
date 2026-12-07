from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcknowledgeJob2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcknowledgeJob2Error:
    def map(self, status_code: int, content: bytes) -> AcknowledgeJob2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


acknowledge_job2_error_mapper: Final[ErrorMapper[AcknowledgeJob2ErrorBody]] = _AcknowledgeJob2Error()
