from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_declaration import PipelineDeclaration, PipelineDeclarationDict
from .tag_model import TagModel, TagModelDict


class CreatePipelineInput(SdkBaseModel):
    pipeline: PipelineDeclaration
    tags: Optional[list[TagModel]] = UNSET
    """The tags for the pipeline."""


class CreatePipelineInputDict(TypedDict):
    pipeline: PipelineDeclarationDict
    tags: NotRequired[list[TagModelDict]]
