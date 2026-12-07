from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeployTargetEventContext(SdkBaseModel):
    ssm_command_id: Optional[str] = Field(default=UNSET, alias="ssmCommandId")
    """The command ID for the event for the deploy action."""

    message: Optional[str] = UNSET
    """The context message for the event for the deploy action."""


class DeployTargetEventContextDict(TypedDict):
    ssm_command_id: NotRequired[str]
    message: NotRequired[str]
