from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_execution import RuleExecution, RuleExecutionDict
from .rule_revision import RuleRevision, RuleRevisionDict


class RuleState(SdkBaseModel):
    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    """The name of the rule."""

    current_revision: Optional[RuleRevision] = Field(default=UNSET, alias="currentRevision")
    latest_execution: Optional[RuleExecution] = Field(default=UNSET, alias="latestExecution")
    entity_url: Optional[str] = Field(default=UNSET, alias="entityUrl")
    """A URL link for more information about the state of the action, such as a details page."""

    revision_url: Optional[str] = Field(default=UNSET, alias="revisionUrl")
    """A URL link for more information about the revision, such as a commit details page."""


class RuleStateDict(TypedDict):
    rule_name: NotRequired[str]
    current_revision: NotRequired[RuleRevisionDict]
    latest_execution: NotRequired[RuleExecutionDict]
    entity_url: NotRequired[str]
    revision_url: NotRequired[str]
