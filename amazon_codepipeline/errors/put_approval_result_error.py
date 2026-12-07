from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutApprovalResultErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutApprovalResultError:
    def map(self, status_code: int, content: bytes) -> PutApprovalResultErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_approval_result_error_mapper: Final[ErrorMapper[PutApprovalResultErrorBody]] = _PutApprovalResultError()
