from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateActionTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateActionTypeError:
    def map(self, status_code: int, content: bytes) -> UpdateActionTypeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_action_type_error_mapper: Final[ErrorMapper[UpdateActionTypeErrorBody]] = _UpdateActionTypeError()
