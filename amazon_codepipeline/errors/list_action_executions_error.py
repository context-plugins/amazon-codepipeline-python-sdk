from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListActionExecutionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListActionExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListActionExecutionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_action_executions_error_mapper: Final[ErrorMapper[ListActionExecutionsErrorBody]] = _ListActionExecutionsError()
