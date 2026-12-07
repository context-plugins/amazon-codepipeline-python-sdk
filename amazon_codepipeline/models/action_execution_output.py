from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_execution_result import ActionExecutionResult, ActionExecutionResultDict
from .artifact_detail import ArtifactDetail, ArtifactDetailDict


class ActionExecutionOutput(SdkBaseModel):
    output_artifacts: Optional[list[ArtifactDetail]] = Field(default=UNSET, alias="outputArtifacts")
    """Details of output artifacts of the action that correspond to the action execution."""

    execution_result: Optional[ActionExecutionResult] = Field(default=UNSET, alias="executionResult")
    output_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="outputVariables")
    """The outputVariables field shows the key-value pairs that were output as part of that execution."""


class ActionExecutionOutputDict(TypedDict):
    output_artifacts: NotRequired[list[ArtifactDetailDict]]
    execution_result: NotRequired[ActionExecutionResultDict]
    output_variables: NotRequired[dict[str, str]]
