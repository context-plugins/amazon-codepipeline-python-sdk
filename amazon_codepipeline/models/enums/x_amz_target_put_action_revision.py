from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutActionRevision(str, Enum):
    CODE_PIPELINE_20150709_PUT_ACTION_REVISION = "CodePipeline_20150709.PutActionRevision"

    __str__ = str.__str__


XAmzTargetPutActionRevisionOrStr: TypeAlias = Annotated[
    XAmzTargetPutActionRevision | str, open_enum_validator(XAmzTargetPutActionRevision)
]
