from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAcknowledgeThirdPartyJobOutput(str, Enum):
    """The status information for the third party job, if any."""

    CREATED = "Created"
    QUEUED = "Queued"
    DISPATCHED = "Dispatched"
    IN_PROGRESS = "InProgress"
    TIMED_OUT = "TimedOut"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


StatusAcknowledgeThirdPartyJobOutputOrStr: TypeAlias = Annotated[
    StatusAcknowledgeThirdPartyJobOutput | str, open_enum_validator(StatusAcknowledgeThirdPartyJobOutput)
]
