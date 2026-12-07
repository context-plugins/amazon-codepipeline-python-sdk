from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWebhooks(str, Enum):
    CODE_PIPELINE_20150709_LIST_WEBHOOKS = "CodePipeline_20150709.ListWebhooks"

    __str__ = str.__str__


XAmzTargetListWebhooksOrStr: TypeAlias = Annotated[
    XAmzTargetListWebhooks | str, open_enum_validator(XAmzTargetListWebhooks)
]
