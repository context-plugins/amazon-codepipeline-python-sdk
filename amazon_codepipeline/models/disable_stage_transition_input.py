from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.transition_type import TransitionTypeOrStr


class DisableStageTransitionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline in which you want to disable the flow of artifacts from one stage to another."""

    stage_name: str = Field(alias="stageName")
    """The name of the stage where you want to disable the inbound or outbound transition of artifacts."""

    transition_type: TransitionTypeOrStr = Field(alias="transitionType")
    """Specifies whether artifacts are prevented from transitioning into the stage and being processed by the actions in
    that stage (inbound), or prevented from transitioning from the stage after they have been processed by the actions
    in that stage (outbound)."""

    reason: str
    """The reason given to the user that a stage is disabled, such as waiting for manual approval or manual tests. This
    message is displayed in the pipeline console UI."""


class DisableStageTransitionInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    transition_type: TransitionTypeOrStr
    reason: str
