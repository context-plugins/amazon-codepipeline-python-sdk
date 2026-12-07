from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutApprovalResult(str, Enum):
    CODE_PIPELINE_20150709_PUT_APPROVAL_RESULT = "CodePipeline_20150709.PutApprovalResult"

    __str__ = str.__str__


XAmzTargetPutApprovalResultOrStr: TypeAlias = Annotated[
    XAmzTargetPutApprovalResult | str, open_enum_validator(XAmzTargetPutApprovalResult)
]
