from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.authentication import AuthenticationOrStr
from .webhook_auth_configuration import WebhookAuthConfiguration, WebhookAuthConfigurationDict
from .webhook_filter_rule import WebhookFilterRule, WebhookFilterRuleDict


class WebhookDefinition(SdkBaseModel):
    name: str
    """The name of the webhook."""

    target_pipeline: str = Field(alias="targetPipeline")
    """The name of the pipeline you want to connect to the webhook."""

    target_action: str = Field(alias="targetAction")
    """The name of the action in a pipeline you want to connect to the webhook. The action must be from the source
    (first) stage of the pipeline."""

    filters: list[WebhookFilterRule]
    """A list of rules applied to the body/payload sent in the POST request to a webhook URL. All defined rules must
    pass for the request to be accepted and the pipeline started."""

    authentication: AuthenticationOrStr
    """Supported options are GITHUB_HMAC, IP, and UNAUTHENTICATED. When creating CodePipeline webhooks, do not use your
    own credentials or reuse the same secret token across multiple webhooks. For optimal security, generate a unique
    secret token for each webhook you create. The secret token is an arbitrary string that you provide, which GitHub
    uses to compute and sign the webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of
    the webhook payloads. Using your own credentials or reusing the same token across multiple webhooks can lead to
    security vulnerabilities. If a s"""

    authentication_configuration: WebhookAuthConfiguration = Field(alias="authenticationConfiguration")


class WebhookDefinitionDict(TypedDict):
    name: str
    target_pipeline: str
    target_action: str
    filters: list[WebhookFilterRuleDict]
    authentication: AuthenticationOrStr
    authentication_configuration: WebhookAuthConfigurationDict
