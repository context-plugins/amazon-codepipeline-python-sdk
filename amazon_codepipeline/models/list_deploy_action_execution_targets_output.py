from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deploy_action_execution_target import DeployActionExecutionTarget, DeployActionExecutionTargetDict


class ListDeployActionExecutionTargetsOutput(SdkBaseModel):
    targets: Optional[list[DeployActionExecutionTarget]] = UNSET
    """The targets for the deploy action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous list action types call, which can be used to return the next
    set of action types in the list."""


class ListDeployActionExecutionTargetsOutputDict(TypedDict):
    targets: NotRequired[list[DeployActionExecutionTargetDict]]
    next_token: NotRequired[str]
