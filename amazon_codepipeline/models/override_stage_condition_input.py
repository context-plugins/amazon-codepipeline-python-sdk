from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.condition_type import ConditionTypeOrStr


class OverrideStageConditionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline with the stage that will override the condition."""

    stage_name: str = Field(alias="stageName")
    """The name of the stage for the override."""

    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The ID of the pipeline execution for the override."""

    condition_type: ConditionTypeOrStr = Field(alias="conditionType")
    """The type of condition to override for the stage, such as entry conditions, failure conditions, or success
    conditions."""


class OverrideStageConditionInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    pipeline_execution_id: str
    condition_type: ConditionTypeOrStr
