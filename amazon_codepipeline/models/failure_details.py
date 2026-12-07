from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_failure_details import TypeFailureDetailsOrStr


class FailureDetails(SdkBaseModel):
    type_: TypeFailureDetailsOrStr = Field(alias="type")
    """The type of the failure."""

    message: str
    """The message about the failure."""

    external_execution_id: Optional[str] = Field(default=UNSET, alias="externalExecutionId")
    """The external ID of the run of the action that failed."""


class FailureDetailsDict(TypedDict):
    type_: TypeFailureDetailsOrStr
    message: str
    external_execution_id: NotRequired[str]
