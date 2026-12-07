from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_execution_input import ActionExecutionInput, ActionExecutionInputDict
from .action_execution_output import ActionExecutionOutput, ActionExecutionOutputDict
from .enums.status_action_execution_detail import StatusActionExecutionDetailOrStr


class ActionExecutionDetail(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The pipeline execution ID for the action execution."""

    action_execution_id: Optional[str] = Field(default=UNSET, alias="actionExecutionId")
    """The action execution ID."""

    pipeline_version: Optional[int] = Field(default=UNSET, alias="pipelineVersion")
    """The version of the pipeline where the action was run."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage that contains the action."""

    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """The name of the action."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time of the action execution."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdateTime")
    """The last update time of the action execution."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The ARN of the user who changed the pipeline execution details."""

    status: Optional[StatusActionExecutionDetailOrStr] = UNSET
    """The status of the action execution. Status categories are InProgress, Succeeded, and Failed."""

    input: Optional[ActionExecutionInput] = UNSET
    output: Optional[ActionExecutionOutput] = UNSET


class ActionExecutionDetailDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
    action_execution_id: NotRequired[str]
    pipeline_version: NotRequired[int]
    stage_name: NotRequired[str]
    action_name: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    status: NotRequired[StatusActionExecutionDetailOrStr]
    input: NotRequired[ActionExecutionInputDict]
    output: NotRequired[ActionExecutionOutputDict]
