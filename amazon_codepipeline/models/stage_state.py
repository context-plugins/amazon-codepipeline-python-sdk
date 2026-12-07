from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_state import ActionState, ActionStateDict
from .retry_stage_metadata import RetryStageMetadata, RetryStageMetadataDict
from .stage_condition_state import StageConditionState, StageConditionStateDict
from .stage_execution import StageExecution, StageExecutionDict
from .transition_state import TransitionState, TransitionStateDict


class StageState(SdkBaseModel):
    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage."""

    inbound_execution: Optional[StageExecution] = Field(default=UNSET, alias="inboundExecution")
    inbound_executions: Optional[list[StageExecution]] = Field(default=UNSET, alias="inboundExecutions")
    """The inbound executions for a stage."""

    inbound_transition_state: Optional[TransitionState] = Field(default=UNSET, alias="inboundTransitionState")
    action_states: Optional[list[ActionState]] = Field(default=UNSET, alias="actionStates")
    """The state of the stage."""

    latest_execution: Optional[StageExecution] = Field(default=UNSET, alias="latestExecution")
    before_entry_condition_state: Optional[StageConditionState] = Field(
        default=UNSET, alias="beforeEntryConditionState"
    )
    on_success_condition_state: Optional[StageConditionState] = Field(default=UNSET, alias="onSuccessConditionState")
    on_failure_condition_state: Optional[StageConditionState] = Field(default=UNSET, alias="onFailureConditionState")
    retry_stage_metadata: Optional[RetryStageMetadata] = Field(default=UNSET, alias="retryStageMetadata")


class StageStateDict(TypedDict):
    stage_name: NotRequired[str]
    inbound_execution: NotRequired[StageExecutionDict]
    inbound_executions: NotRequired[list[StageExecutionDict]]
    inbound_transition_state: NotRequired[TransitionStateDict]
    action_states: NotRequired[list[ActionStateDict]]
    latest_execution: NotRequired[StageExecutionDict]
    before_entry_condition_state: NotRequired[StageConditionStateDict]
    on_success_condition_state: NotRequired[StageConditionStateDict]
    on_failure_condition_state: NotRequired[StageConditionStateDict]
    retry_stage_metadata: NotRequired[RetryStageMetadataDict]
