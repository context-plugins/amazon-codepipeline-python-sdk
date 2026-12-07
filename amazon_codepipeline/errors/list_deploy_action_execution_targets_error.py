from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDeployActionExecutionTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDeployActionExecutionTargetsError:
    def map(self, status_code: int, content: bytes) -> ListDeployActionExecutionTargetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_deploy_action_execution_targets_error_mapper: Final[
    ErrorMapper[ListDeployActionExecutionTargetsErrorBody]
] = _ListDeployActionExecutionTargetsError()
