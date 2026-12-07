from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookFilterRule(SdkBaseModel):
    json_path: str = Field(alias="jsonPath")
    """A JsonPath expression that is applied to the body/payload of the webhook. The value selected by the JsonPath
    expression must match the value specified in the MatchEquals field. Otherwise, the request is ignored. For more
    information, see Java JsonPath implementation in GitHub."""

    match_equals: Optional[str] = Field(default=UNSET, alias="matchEquals")
    """The value selected by the JsonPath expression must match what is supplied in the MatchEquals field. Otherwise,
    the request is ignored. Properties from the target action configuration can be included as placeholders in this
    value by surrounding the action configuration key with curly brackets. For example, if the value supplied here is
    "refs/heads/{Branch}" and the target action has an action configuration property called "Branch" with a value of
    "main", the MatchEquals value is evaluated as "refs/heads/main". For a list of action configuration properties for
    built-in action types, see Pipeline"""


class WebhookFilterRuleDict(TypedDict):
    json_path: str
    match_equals: NotRequired[str]
