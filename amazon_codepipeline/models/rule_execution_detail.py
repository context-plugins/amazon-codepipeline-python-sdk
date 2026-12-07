from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_rule_execution_detail import StatusRuleExecutionDetailOrStr
from .rule_execution_input import RuleExecutionInput, RuleExecutionInputDict
from .rule_execution_output import RuleExecutionOutput, RuleExecutionOutputDict


class RuleExecutionDetail(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The ID of the pipeline execution in the stage where the rule was run. Use the GetPipelineState action to retrieve
    the current pipelineExecutionId of the stage."""

    rule_execution_id: Optional[str] = Field(default=UNSET, alias="ruleExecutionId")
    """The ID of the run for the rule."""

    pipeline_version: Optional[int] = Field(default=UNSET, alias="pipelineVersion")
    """The version number of the pipeline with the stage where the rule was run."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage where the rule was run."""

    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    """The name of the rule that was run in the stage."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time of the rule execution."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdateTime")
    """The date and time of the last change to the rule execution, in timestamp format."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The ARN of the user who changed the rule execution details."""

    status: Optional[StatusRuleExecutionDetailOrStr] = UNSET
    """The status of the rule execution. Status categories are InProgress, Succeeded, and Failed."""

    input: Optional[RuleExecutionInput] = UNSET
    output: Optional[RuleExecutionOutput] = UNSET


class RuleExecutionDetailDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
    rule_execution_id: NotRequired[str]
    pipeline_version: NotRequired[int]
    stage_name: NotRequired[str]
    rule_name: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    status: NotRequired[StatusRuleExecutionDetailOrStr]
    input: NotRequired[RuleExecutionInputDict]
    output: NotRequired[RuleExecutionOutputDict]
