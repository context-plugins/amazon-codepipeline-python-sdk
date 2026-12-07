from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutThirdPartyJobSuccessResultErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutThirdPartyJobSuccessResultError:
    def map(self, status_code: int, content: bytes) -> PutThirdPartyJobSuccessResultErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_third_party_job_success_result_error_mapper: Final[
    ErrorMapper[PutThirdPartyJobSuccessResultErrorBody]
] = _PutThirdPartyJobSuccessResultError()
