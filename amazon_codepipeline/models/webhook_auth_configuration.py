from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookAuthConfiguration(SdkBaseModel):
    allowed_ip_range: Optional[str] = Field(default=UNSET, alias="AllowedIPRange")
    """The property used to configure acceptance of webhooks in an IP address range. For IP, only the AllowedIPRange
    property must be set. This property must be set to a valid CIDR range."""

    secret_token: Optional[str] = Field(default=UNSET, alias="SecretToken")
    """The property used to configure GitHub authentication. For GITHUB_HMAC, only the SecretToken property must be set.
    When creating CodePipeline webhooks, do not use your own credentials or reuse the same secret token across multiple
    webhooks. For optimal security, generate a unique secret token for each webhook you create. The secret token is an
    arbitrary string that you provide, which GitHub uses to compute and sign the webhook payloads sent to CodePipeline,
    for protecting the integrity and authenticity of the webhook payloads. Using your own credentials or reusing the
    same token across multiple"""


class WebhookAuthConfigurationDict(TypedDict):
    allowed_ip_range: NotRequired[str]
    secret_token: NotRequired[str]
