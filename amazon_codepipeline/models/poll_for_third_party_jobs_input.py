from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type_id import ActionTypeId, ActionTypeIdDict


class PollForThirdPartyJobsInput(SdkBaseModel):
    action_type_id: ActionTypeId = Field(alias="actionTypeId")
    max_batch_size: Optional[int] = Field(default=UNSET, alias="maxBatchSize")
    """The maximum number of jobs to return in a poll for jobs call."""


class PollForThirdPartyJobsInputDict(TypedDict):
    action_type_id: ActionTypeIdDict
    max_batch_size: NotRequired[int]
