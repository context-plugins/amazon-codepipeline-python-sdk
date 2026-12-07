from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutWebhook(str, Enum):
    CODE_PIPELINE_20150709_PUT_WEBHOOK = "CodePipeline_20150709.PutWebhook"

    __str__ = str.__str__


XAmzTargetPutWebhookOrStr: TypeAlias = Annotated[XAmzTargetPutWebhook | str, open_enum_validator(XAmzTargetPutWebhook)]
