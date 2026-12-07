from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterWebhookWithThirdParty(str, Enum):
    CODE_PIPELINE_20150709_DEREGISTER_WEBHOOK_WITH_THIRD_PARTY = "CodePipeline_20150709.DeregisterWebhookWithThirdParty"

    __str__ = str.__str__


XAmzTargetDeregisterWebhookWithThirdPartyOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterWebhookWithThirdParty | str, open_enum_validator(XAmzTargetDeregisterWebhookWithThirdParty)
]
