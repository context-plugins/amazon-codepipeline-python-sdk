from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterWebhookWithThirdPartyInput(SdkBaseModel):
    webhook_name: Optional[str] = Field(default=UNSET, alias="webhookName")
    """The name of an existing webhook created with PutWebhook to register with a supported third party."""


class RegisterWebhookWithThirdPartyInputDict(TypedDict):
    webhook_name: NotRequired[str]
