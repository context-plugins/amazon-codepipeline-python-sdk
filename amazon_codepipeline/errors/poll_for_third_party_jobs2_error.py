from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PollForThirdPartyJobs2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PollForThirdPartyJobs2Error:
    def map(self, status_code: int, content: bytes) -> PollForThirdPartyJobs2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


poll_for_third_party_jobs2_error_mapper: Final[
    ErrorMapper[PollForThirdPartyJobs2ErrorBody]
] = _PollForThirdPartyJobs2Error()
