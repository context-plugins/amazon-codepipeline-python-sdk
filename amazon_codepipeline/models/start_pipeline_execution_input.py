from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_variable import PipelineVariable, PipelineVariableDict
from .source_revision_override import SourceRevisionOverride, SourceRevisionOverrideDict


class StartPipelineExecutionInput(SdkBaseModel):
    name: str
    """The name of the pipeline to start."""

    variables: Optional[list[PipelineVariable]] = UNSET
    r"""A list that overrides pipeline variables for a pipeline execution that's being started. Variable names must
    match [A-Za-z0-9@\-_]+, and the values can be anything except an empty string."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """The system-generated unique ID used to identify a unique execution request."""

    source_revisions: Optional[list[SourceRevisionOverride]] = Field(default=UNSET, alias="sourceRevisions")
    """A list that allows you to specify, or override, the source revision for a pipeline execution that's being
    started. A source revision is the version with all the changes to your application code, or source artifact, for the
    pipeline execution."""


class StartPipelineExecutionInputDict(TypedDict):
    name: str
    variables: NotRequired[list[PipelineVariableDict]]
    client_request_token: NotRequired[str]
    source_revisions: NotRequired[list[SourceRevisionOverrideDict]]
