from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OverrideStageConditionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OverrideStageConditionError:
    def map(self, status_code: int, content: bytes) -> OverrideStageConditionErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


override_stage_condition_error_mapper: Final[
    ErrorMapper[OverrideStageConditionErrorBody]
] = _OverrideStageConditionError()
