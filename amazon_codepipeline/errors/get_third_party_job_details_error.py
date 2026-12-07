from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetThirdPartyJobDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetThirdPartyJobDetailsError:
    def map(self, status_code: int, content: bytes) -> GetThirdPartyJobDetailsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_third_party_job_details_error_mapper: Final[
    ErrorMapper[GetThirdPartyJobDetailsErrorBody]
] = _GetThirdPartyJobDetailsError()
