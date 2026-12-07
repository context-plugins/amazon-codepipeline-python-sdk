from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteWebhookInput(SdkBaseModel):
    name: str
    """The name of the webhook you want to delete."""


class DeleteWebhookInputDict(TypedDict):
    name: str
