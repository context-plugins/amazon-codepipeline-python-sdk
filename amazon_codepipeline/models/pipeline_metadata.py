from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PipelineMetadata(SdkBaseModel):
    pipeline_arn: Optional[str] = Field(default=UNSET, alias="pipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time the pipeline was created, in timestamp format."""

    updated: Optional[RFC3339DateTime] = UNSET
    """The date and time the pipeline was last updated, in timestamp format."""

    polling_disabled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pollingDisabledAt")
    """The date and time that polling for source changes (periodic checks) was stopped for the pipeline, in timestamp
    format. Pipelines that are inactive for longer than 30 days will have polling disabled for the pipeline. For more
    information, see pollingDisabledAt in the pipeline structure reference. For the steps to migrate your pipeline from
    polling to event-based change detection, see Migrate polling pipelines to use event-based change detection. You can
    migrate (update) a polling pipeline to use event-based change detection. For example, for a pipeline with a
    CodeCommit source, we recommend you"""


class PipelineMetadataDict(TypedDict):
    pipeline_arn: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    updated: NotRequired[RFC3339DateTime]
    polling_disabled_at: NotRequired[RFC3339DateTime]
