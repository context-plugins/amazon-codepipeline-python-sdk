from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterWebhookWithThirdPartyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterWebhookWithThirdPartyError:
    def map(self, status_code: int, content: bytes) -> DeregisterWebhookWithThirdPartyErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_webhook_with_third_party_error_mapper: Final[
    ErrorMapper[DeregisterWebhookWithThirdPartyErrorBody]
] = _DeregisterWebhookWithThirdPartyError()
