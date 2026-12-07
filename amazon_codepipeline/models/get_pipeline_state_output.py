from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .stage_state import StageState, StageStateDict


class GetPipelineStateOutput(SdkBaseModel):
    pipeline_name: Optional[str] = Field(default=UNSET, alias="pipelineName")
    """The name of the pipeline for which you want to get the state."""

    pipeline_version: Optional[int] = Field(default=UNSET, alias="pipelineVersion")
    """The version number of the pipeline. A newly created pipeline is always assigned a version number of 1."""

    stage_states: Optional[list[StageState]] = Field(default=UNSET, alias="stageStates")
    """A list of the pipeline stage output information, including stage name, state, most recent run details, whether
    the stage is disabled, and other data."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time the pipeline was created, in timestamp format."""

    updated: Optional[RFC3339DateTime] = UNSET
    """The date and time the pipeline was last updated, in timestamp format."""


class GetPipelineStateOutputDict(TypedDict):
    pipeline_name: NotRequired[str]
    pipeline_version: NotRequired[int]
    stage_states: NotRequired[list[StageStateDict]]
    created: NotRequired[RFC3339DateTime]
    updated: NotRequired[RFC3339DateTime]
