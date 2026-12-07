from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PollForJobs2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PollForJobs2Error:
    def map(self, status_code: int, content: bytes) -> PollForJobs2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


poll_for_jobs2_error_mapper: Final[ErrorMapper[PollForJobs2ErrorBody]] = _PollForJobs2Error()
