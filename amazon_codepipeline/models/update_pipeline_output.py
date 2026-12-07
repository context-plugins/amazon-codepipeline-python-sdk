from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_declaration import PipelineDeclaration, PipelineDeclarationDict


class UpdatePipelineOutput(SdkBaseModel):
    pipeline: Optional[PipelineDeclaration] = UNSET


class UpdatePipelineOutputDict(TypedDict):
    pipeline: NotRequired[PipelineDeclarationDict]
