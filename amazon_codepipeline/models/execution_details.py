from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExecutionDetails(SdkBaseModel):
    summary: Optional[str] = UNSET
    """The summary of the current status of the actions."""

    external_execution_id: Optional[str] = Field(default=UNSET, alias="externalExecutionId")
    """The system-generated unique ID of this action used to identify this job worker in any external systems, such as
    CodeDeploy."""

    percent_complete: Optional[int] = Field(default=UNSET, alias="percentComplete")
    """The percentage of work completed on the action, represented on a scale of 0 to 100 percent."""


class ExecutionDetailsDict(TypedDict):
    summary: NotRequired[str]
    external_execution_id: NotRequired[str]
    percent_complete: NotRequired[int]
