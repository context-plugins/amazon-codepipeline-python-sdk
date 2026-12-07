from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableStageTransitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableStageTransitionError:
    def map(self, status_code: int, content: bytes) -> DisableStageTransitionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_stage_transition_error_mapper: Final[
    ErrorMapper[DisableStageTransitionErrorBody]
] = _DisableStageTransitionError()
