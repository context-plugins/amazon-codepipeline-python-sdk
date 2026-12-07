from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatestRetryTrigger(str, Enum):
    """The latest trigger for a specific stage where manual or automatic retries have been made upon stage failure."""

    AUTOMATED_STAGE_RETRY = "AutomatedStageRetry"
    MANUAL_STAGE_RETRY = "ManualStageRetry"

    __str__ = str.__str__


LatestRetryTriggerOrStr: TypeAlias = Annotated[LatestRetryTrigger | str, open_enum_validator(LatestRetryTrigger)]
