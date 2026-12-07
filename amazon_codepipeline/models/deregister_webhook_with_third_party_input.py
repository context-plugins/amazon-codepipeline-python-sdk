from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeregisterWebhookWithThirdPartyInput(SdkBaseModel):
    webhook_name: Optional[str] = Field(default=UNSET, alias="webhookName")
    """The name of the webhook you want to deregister."""


class DeregisterWebhookWithThirdPartyInputDict(TypedDict):
    webhook_name: NotRequired[str]
