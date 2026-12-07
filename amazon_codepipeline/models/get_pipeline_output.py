from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_declaration import PipelineDeclaration, PipelineDeclarationDict
from .pipeline_metadata import PipelineMetadata, PipelineMetadataDict


class GetPipelineOutput(SdkBaseModel):
    pipeline: Optional[PipelineDeclaration] = UNSET
    metadata: Optional[PipelineMetadata] = UNSET


class GetPipelineOutputDict(TypedDict):
    pipeline: NotRequired[PipelineDeclarationDict]
    metadata: NotRequired[PipelineMetadataDict]
