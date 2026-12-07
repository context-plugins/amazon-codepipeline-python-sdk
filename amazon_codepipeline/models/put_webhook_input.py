from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .webhook_definition import WebhookDefinition, WebhookDefinitionDict


class PutWebhookInput(SdkBaseModel):
    webhook: WebhookDefinition
    tags: Optional[list[TagModel]] = UNSET
    """The tags for the webhook."""


class PutWebhookInputDict(TypedDict):
    webhook: WebhookDefinitionDict
    tags: NotRequired[list[TagModelDict]]
