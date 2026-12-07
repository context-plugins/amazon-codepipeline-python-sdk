from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcknowledgeThirdPartyJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcknowledgeThirdPartyJobError:
    def map(self, status_code: int, content: bytes) -> AcknowledgeThirdPartyJobErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


acknowledge_third_party_job_error_mapper: Final[
    ErrorMapper[AcknowledgeThirdPartyJobErrorBody]
] = _AcknowledgeThirdPartyJobError()
