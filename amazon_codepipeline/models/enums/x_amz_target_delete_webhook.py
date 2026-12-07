from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWebhook(str, Enum):
    CODE_PIPELINE_20150709_DELETE_WEBHOOK = "CodePipeline_20150709.DeleteWebhook"

    __str__ = str.__str__


XAmzTargetDeleteWebhookOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWebhook | str, open_enum_validator(XAmzTargetDeleteWebhook)
]
