from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetActionTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetActionTypeError:
    def map(self, status_code: int, content: bytes) -> GetActionTypeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_action_type_error_mapper: Final[ErrorMapper[GetActionTypeErrorBody]] = _GetActionTypeError()
