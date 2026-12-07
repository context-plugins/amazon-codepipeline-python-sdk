from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition import Condition, ConditionDict
from .enums.result_failure_conditions import ResultFailureConditionsOrStr
from .retry_configuration import RetryConfiguration, RetryConfigurationDict


class FailureConditions(SdkBaseModel):
    result: Optional[ResultFailureConditionsOrStr] = UNSET
    """The specified result for when the failure conditions are met, such as rolling back the stage."""

    retry_configuration: Optional[RetryConfiguration] = Field(default=UNSET, alias="retryConfiguration")
    conditions: Optional[list[Condition]] = UNSET
    """The conditions that are configured as failure conditions. For more information about conditions, see Stage
    conditions and How do stage conditions work?."""


class FailureConditionsDict(TypedDict):
    result: NotRequired[ResultFailureConditionsOrStr]
    retry_configuration: NotRequired[RetryConfigurationDict]
    conditions: NotRequired[list[ConditionDict]]
