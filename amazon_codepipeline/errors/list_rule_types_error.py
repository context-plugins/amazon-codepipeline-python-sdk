from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRuleTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRuleTypesError:
    def map(self, status_code: int, content: bytes) -> ListRuleTypesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_rule_types_error_mapper: Final[ErrorMapper[ListRuleTypesErrorBody]] = _ListRuleTypesError()
