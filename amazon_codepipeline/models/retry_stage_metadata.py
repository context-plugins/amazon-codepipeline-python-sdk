from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.latest_retry_trigger import LatestRetryTriggerOrStr


class RetryStageMetadata(SdkBaseModel):
    auto_stage_retry_attempt: Optional[int] = Field(default=UNSET, alias="autoStageRetryAttempt")
    """The number of attempts for a specific stage with automatic retry on stage failure. One attempt is allowed for
    automatic stage retry on failure."""

    manual_stage_retry_attempt: Optional[int] = Field(default=UNSET, alias="manualStageRetryAttempt")
    """The number of attempts for a specific stage where manual retries have been made upon stage failure."""

    latest_retry_trigger: Optional[LatestRetryTriggerOrStr] = Field(default=UNSET, alias="latestRetryTrigger")
    """The latest trigger for a specific stage where manual or automatic retries have been made upon stage failure."""


class RetryStageMetadataDict(TypedDict):
    auto_stage_retry_attempt: NotRequired[int]
    manual_stage_retry_attempt: NotRequired[int]
    latest_retry_trigger: NotRequired[LatestRetryTriggerOrStr]
