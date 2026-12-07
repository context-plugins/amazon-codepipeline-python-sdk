from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_acknowledge_third_party_job_output import StatusAcknowledgeThirdPartyJobOutputOrStr


class AcknowledgeThirdPartyJobOutput(SdkBaseModel):
    status: Optional[StatusAcknowledgeThirdPartyJobOutputOrStr] = UNSET
    """The status information for the third party job, if any."""


class AcknowledgeThirdPartyJobOutputDict(TypedDict):
    status: NotRequired[StatusAcknowledgeThirdPartyJobOutputOrStr]
