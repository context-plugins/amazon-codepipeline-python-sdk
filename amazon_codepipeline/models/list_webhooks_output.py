from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_webhook_item import ListWebhookItem, ListWebhookItemDict


class ListWebhooksOutput(SdkBaseModel):
    webhooks: Optional[list[ListWebhookItem]] = UNSET
    """The JSON detail returned for each webhook in the list output for the ListWebhooks call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the amount of returned information is significantly large, an identifier is also returned and can be used in a
    subsequent ListWebhooks call to return the next set of webhooks in the list."""


class ListWebhooksOutputDict(TypedDict):
    webhooks: NotRequired[list[ListWebhookItemDict]]
    next_token: NotRequired[str]
