from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trigger_type import TriggerTypeOrStr


class ExecutionTrigger(SdkBaseModel):
    trigger_type: Optional[TriggerTypeOrStr] = Field(default=UNSET, alias="triggerType")
    """The type of change-detection method, command, or user interaction that started a pipeline execution."""

    trigger_detail: Optional[str] = Field(default=UNSET, alias="triggerDetail")
    """Detail related to the event that started a pipeline execution, such as the webhook ARN of the webhook that
    triggered the pipeline execution or the user ARN for a user-initiated start-pipeline-execution CLI command."""


class ExecutionTriggerDict(TypedDict):
    trigger_type: NotRequired[TriggerTypeOrStr]
    trigger_detail: NotRequired[str]
