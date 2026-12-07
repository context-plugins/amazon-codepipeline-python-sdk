from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .deploy_target_event_context import DeployTargetEventContext, DeployTargetEventContextDict


class DeployTargetEvent(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the event for the deploy action."""

    status: Optional[str] = UNSET
    """The status of the event for the deploy action."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time for the event for the deploy action."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end time for the event for the deploy action."""

    context: Optional[DeployTargetEventContext] = UNSET


class DeployTargetEventDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    context: NotRequired[DeployTargetEventContextDict]
