from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_approval_result import StatusApprovalResultOrStr


class ApprovalResult(SdkBaseModel):
    summary: str
    """The summary of the current status of the approval request."""

    status: StatusApprovalResultOrStr
    """The response submitted by a reviewer assigned to an approval action request."""


class ApprovalResultDict(TypedDict):
    summary: str
    status: StatusApprovalResultOrStr
