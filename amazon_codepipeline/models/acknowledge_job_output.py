from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class AcknowledgeJobOutput(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """Whether the job worker has received the specified job."""


class AcknowledgeJobOutputDict(TypedDict):
    status: NotRequired[StatusOrStr]
