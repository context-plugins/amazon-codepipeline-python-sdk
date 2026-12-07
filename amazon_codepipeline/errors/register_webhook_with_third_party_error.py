from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterWebhookWithThirdPartyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterWebhookWithThirdPartyError:
    def map(self, status_code: int, content: bytes) -> RegisterWebhookWithThirdPartyErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_webhook_with_third_party_error_mapper: Final[
    ErrorMapper[RegisterWebhookWithThirdPartyErrorBody]
] = _RegisterWebhookWithThirdPartyError()
