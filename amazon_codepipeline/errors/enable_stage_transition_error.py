from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableStageTransitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableStageTransitionError:
    def map(self, status_code: int, content: bytes) -> EnableStageTransitionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_stage_transition_error_mapper: Final[ErrorMapper[EnableStageTransitionErrorBody]] = _EnableStageTransitionError()
