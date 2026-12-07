from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.execution_mode import ExecutionModeOrStr
from .enums.pipeline_type import PipelineTypeOrStr


class PipelineSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the pipeline."""

    version: Optional[int] = UNSET
    """The version number of the pipeline."""

    pipeline_type: Optional[PipelineTypeOrStr] = Field(default=UNSET, alias="pipelineType")
    """CodePipeline provides the following pipeline types, which differ in characteristics and price, so that you can
    tailor your pipeline features and cost to the needs of your applications. V1 type pipelines have a JSON structure
    that contains standard pipeline, stage, and action-level parameters. V2 type pipelines have the same structure as a
    V1 type, along with additional parameters for release safety and trigger configuration. Including V2 parameters,
    such as triggers on Git tags, in the pipeline JSON when creating or updating a pipeline will result in the pipeline
    having the V2 type of pipeline"""

    execution_mode: Optional[ExecutionModeOrStr] = Field(default=UNSET, alias="executionMode")
    """The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time the pipeline was created, in timestamp format."""

    updated: Optional[RFC3339DateTime] = UNSET
    """The date and time of the last update to the pipeline, in timestamp format."""


class PipelineSummaryDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[int]
    pipeline_type: NotRequired[PipelineTypeOrStr]
    execution_mode: NotRequired[ExecutionModeOrStr]
    created: NotRequired[RFC3339DateTime]
    updated: NotRequired[RFC3339DateTime]
