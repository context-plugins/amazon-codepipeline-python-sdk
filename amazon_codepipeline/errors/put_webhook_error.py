from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutWebhookErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutWebhookError:
    def map(self, status_code: int, content: bytes) -> PutWebhookErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_webhook_error_mapper: Final[ErrorMapper[PutWebhookErrorBody]] = _PutWebhookError()
