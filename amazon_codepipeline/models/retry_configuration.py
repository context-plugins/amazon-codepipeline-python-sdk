from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.retry_mode import RetryModeOrStr


class RetryConfiguration(SdkBaseModel):
    retry_mode: Optional[RetryModeOrStr] = Field(default=UNSET, alias="retryMode")
    """The method that you want to configure for automatic stage retry on stage failure. You can specify to retry only
    failed action in the stage or all actions in the stage."""


class RetryConfigurationDict(TypedDict):
    retry_mode: NotRequired[RetryModeOrStr]
