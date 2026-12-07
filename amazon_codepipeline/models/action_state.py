from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_execution import ActionExecution, ActionExecutionDict
from .action_revision import ActionRevision, ActionRevisionDict


class ActionState(SdkBaseModel):
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """The name of the action."""

    current_revision: Optional[ActionRevision] = Field(default=UNSET, alias="currentRevision")
    latest_execution: Optional[ActionExecution] = Field(default=UNSET, alias="latestExecution")
    entity_url: Optional[str] = Field(default=UNSET, alias="entityUrl")
    """A URL link for more information about the state of the action, such as a deployment group details page."""

    revision_url: Optional[str] = Field(default=UNSET, alias="revisionUrl")
    """A URL link for more information about the revision, such as a commit details page."""


class ActionStateDict(TypedDict):
    action_name: NotRequired[str]
    current_revision: NotRequired[ActionRevisionDict]
    latest_execution: NotRequired[ActionExecutionDict]
    entity_url: NotRequired[str]
    revision_url: NotRequired[str]
