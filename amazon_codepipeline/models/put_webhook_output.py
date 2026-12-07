from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_webhook_item import ListWebhookItem, ListWebhookItemDict


class PutWebhookOutput(SdkBaseModel):
    webhook: Optional[ListWebhookItem] = UNSET


class PutWebhookOutputDict(TypedDict):
    webhook: NotRequired[ListWebhookItemDict]
