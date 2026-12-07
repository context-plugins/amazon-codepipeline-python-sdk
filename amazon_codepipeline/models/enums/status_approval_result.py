from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusApprovalResult(str, Enum):
    """The response submitted by a reviewer assigned to an approval action request."""

    APPROVED = "Approved"
    REJECTED = "Rejected"

    __str__ = str.__str__


StatusApprovalResultOrStr: TypeAlias = Annotated[StatusApprovalResult | str, open_enum_validator(StatusApprovalResult)]
