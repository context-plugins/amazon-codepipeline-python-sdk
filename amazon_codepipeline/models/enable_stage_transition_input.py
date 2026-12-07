from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.transition_type_enable_stage_transition_input import TransitionTypeEnableStageTransitionInputOrStr


class EnableStageTransitionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline in which you want to enable the flow of artifacts from one stage to another."""

    stage_name: str = Field(alias="stageName")
    """The name of the stage where you want to enable the transition of artifacts, either into the stage (inbound) or
    from that stage to the next stage (outbound)."""

    transition_type: TransitionTypeEnableStageTransitionInputOrStr = Field(alias="transitionType")
    """Specifies whether artifacts are allowed to enter the stage and be processed by the actions in that stage
    (inbound) or whether already processed artifacts are allowed to transition to the next stage (outbound)."""


class EnableStageTransitionInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    transition_type: TransitionTypeEnableStageTransitionInputOrStr
