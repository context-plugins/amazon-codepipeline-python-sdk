from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PutApprovalResultOutput(SdkBaseModel):
    approved_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="approvedAt")
    """The timestamp showing when the approval or rejection was submitted."""


class PutApprovalResultOutputDict(TypedDict):
    approved_at: NotRequired[RFC3339DateTime]
