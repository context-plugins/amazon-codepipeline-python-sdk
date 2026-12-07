from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .deploy_target_event import DeployTargetEvent, DeployTargetEventDict


class DeployActionExecutionTarget(SdkBaseModel):
    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The ID of the target for the deploy action."""

    target_type: Optional[str] = Field(default=UNSET, alias="targetType")
    """The type of target for the deploy action."""

    status: Optional[str] = UNSET
    """The status of the deploy action."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time for the deploy action."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end time for the deploy action."""

    events: Optional[list[DeployTargetEvent]] = UNSET
    """The lifecycle events for the deploy action."""


class DeployActionExecutionTargetDict(TypedDict):
    target_id: NotRequired[str]
    target_type: NotRequired[str]
    status: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    events: NotRequired[list[DeployTargetEventDict]]
