from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterWebhookWithThirdParty(str, Enum):
    CODE_PIPELINE_20150709_REGISTER_WEBHOOK_WITH_THIRD_PARTY = "CodePipeline_20150709.RegisterWebhookWithThirdParty"

    __str__ = str.__str__


XAmzTargetRegisterWebhookWithThirdPartyOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterWebhookWithThirdParty | str, open_enum_validator(XAmzTargetRegisterWebhookWithThirdParty)
]
