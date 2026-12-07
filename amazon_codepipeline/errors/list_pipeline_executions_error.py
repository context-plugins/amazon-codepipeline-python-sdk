from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPipelineExecutionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPipelineExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListPipelineExecutionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_pipeline_executions_error_mapper: Final[
    ErrorMapper[ListPipelineExecutionsErrorBody]
] = _ListPipelineExecutionsError()
