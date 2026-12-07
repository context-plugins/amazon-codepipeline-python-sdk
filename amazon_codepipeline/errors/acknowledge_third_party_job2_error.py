from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcknowledgeThirdPartyJob2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcknowledgeThirdPartyJob2Error:
    def map(self, status_code: int, content: bytes) -> AcknowledgeThirdPartyJob2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


acknowledge_third_party_job2_error_mapper: Final[
    ErrorMapper[AcknowledgeThirdPartyJob2ErrorBody]
] = _AcknowledgeThirdPartyJob2Error()
