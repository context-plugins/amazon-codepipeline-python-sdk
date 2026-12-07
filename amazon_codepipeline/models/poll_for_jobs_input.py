from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type_id import ActionTypeId, ActionTypeIdDict


class PollForJobsInput(SdkBaseModel):
    action_type_id: ActionTypeId = Field(alias="actionTypeId")
    max_batch_size: Optional[int] = Field(default=UNSET, alias="maxBatchSize")
    """The maximum number of jobs to return in a poll for jobs call."""

    query_param: Optional[dict[str, str]] = Field(default=UNSET, alias="queryParam")
    """A map of property names and values. For an action type with no queryable properties, this value must be null or
    an empty map. For an action type with a queryable property, you must supply that property as a key in the map. Only
    jobs whose action configuration matches the mapped value are returned."""


class PollForJobsInputDict(TypedDict):
    action_type_id: ActionTypeIdDict
    max_batch_size: NotRequired[int]
    query_param: NotRequired[dict[str, str]]
