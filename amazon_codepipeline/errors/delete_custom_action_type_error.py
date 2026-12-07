from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCustomActionTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCustomActionTypeError:
    def map(self, status_code: int, content: bytes) -> DeleteCustomActionTypeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_custom_action_type_error_mapper: Final[
    ErrorMapper[DeleteCustomActionTypeErrorBody]
] = _DeleteCustomActionTypeError()
