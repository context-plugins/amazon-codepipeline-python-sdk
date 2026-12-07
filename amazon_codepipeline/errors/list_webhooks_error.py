from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListWebhooksErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListWebhooksError:
    def map(self, status_code: int, content: bytes) -> ListWebhooksErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_webhooks_error_mapper: Final[ErrorMapper[ListWebhooksErrorBody]] = _ListWebhooksError()
