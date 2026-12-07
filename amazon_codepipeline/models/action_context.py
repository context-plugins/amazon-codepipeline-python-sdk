from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionContext(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the action in the context of a job."""

    action_execution_id: Optional[str] = Field(default=UNSET, alias="actionExecutionId")
    """The system-generated unique ID that corresponds to an action's execution."""


class ActionContextDict(TypedDict):
    name: NotRequired[str]
    action_execution_id: NotRequired[str]
