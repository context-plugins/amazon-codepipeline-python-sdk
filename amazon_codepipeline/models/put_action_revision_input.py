from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action_revision import ActionRevision, ActionRevisionDict


class PutActionRevisionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline that starts processing the revision to the source."""

    stage_name: str = Field(alias="stageName")
    """The name of the stage that contains the action that acts on the revision."""

    action_name: str = Field(alias="actionName")
    """The name of the action that processes the revision."""

    action_revision: ActionRevision = Field(alias="actionRevision")


class PutActionRevisionInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    action_name: str
    action_revision: ActionRevisionDict
