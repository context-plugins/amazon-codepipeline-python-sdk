from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PollForJobsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PollForJobsError:
    def map(self, status_code: int, content: bytes) -> PollForJobsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


poll_for_jobs_error_mapper: Final[ErrorMapper[PollForJobsErrorBody]] = _PollForJobsError()
