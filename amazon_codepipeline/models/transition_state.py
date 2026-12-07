from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TransitionState(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Whether the transition between stages is enabled (true) or disabled (false)."""

    last_changed_by: Optional[str] = Field(default=UNSET, alias="lastChangedBy")
    """The ID of the user who last changed the transition state."""

    last_changed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastChangedAt")
    """The timestamp when the transition state was last changed."""

    disabled_reason: Optional[str] = Field(default=UNSET, alias="disabledReason")
    """The user-specified reason why the transition between two stages of a pipeline was disabled."""


class TransitionStateDict(TypedDict):
    enabled: NotRequired[bool]
    last_changed_by: NotRequired[str]
    last_changed_at: NotRequired[RFC3339DateTime]
    disabled_reason: NotRequired[str]
