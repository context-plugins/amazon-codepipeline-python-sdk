from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PollForThirdPartyJobsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PollForThirdPartyJobsError:
    def map(self, status_code: int, content: bytes) -> PollForThirdPartyJobsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


poll_for_third_party_jobs_error_mapper: Final[
    ErrorMapper[PollForThirdPartyJobsErrorBody]
] = _PollForThirdPartyJobsError()
