from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAcknowledgeThirdPartyJob(str, Enum):
    CODE_PIPELINE_20150709_ACKNOWLEDGE_THIRD_PARTY_JOB = "CodePipeline_20150709.AcknowledgeThirdPartyJob"

    __str__ = str.__str__


XAmzTargetAcknowledgeThirdPartyJobOrStr: TypeAlias = Annotated[
    XAmzTargetAcknowledgeThirdPartyJob | str, open_enum_validator(XAmzTargetAcknowledgeThirdPartyJob)
]
