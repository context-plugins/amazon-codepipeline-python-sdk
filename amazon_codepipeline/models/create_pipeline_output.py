from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_declaration import PipelineDeclaration, PipelineDeclarationDict
from .tag_model import TagModel, TagModelDict


class CreatePipelineOutput(SdkBaseModel):
    pipeline: Optional[PipelineDeclaration] = UNSET
    tags: Optional[list[TagModel]] = UNSET
    """Specifies the tags applied to the pipeline."""


class CreatePipelineOutputDict(TypedDict):
    pipeline: NotRequired[PipelineDeclarationDict]
    tags: NotRequired[list[TagModelDict]]
