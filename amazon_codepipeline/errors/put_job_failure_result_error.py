from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutJobFailureResultErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutJobFailureResultError:
    def map(self, status_code: int, content: bytes) -> PutJobFailureResultErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_job_failure_result_error_mapper: Final[ErrorMapper[PutJobFailureResultErrorBody]] = _PutJobFailureResultError()
