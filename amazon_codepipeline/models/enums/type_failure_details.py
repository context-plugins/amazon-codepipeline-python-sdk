from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFailureDetails(str, Enum):
    """The type of the failure."""

    JOB_FAILED = "JobFailed"
    CONFIGURATION_ERROR = "ConfigurationError"
    PERMISSION_ERROR = "PermissionError"
    REVISION_OUT_OF_SYNC = "RevisionOutOfSync"
    REVISION_UNAVAILABLE = "RevisionUnavailable"
    SYSTEM_UNAVAILABLE = "SystemUnavailable"

    __str__ = str.__str__


TypeFailureDetailsOrStr: TypeAlias = Annotated[TypeFailureDetails | str, open_enum_validator(TypeFailureDetails)]
