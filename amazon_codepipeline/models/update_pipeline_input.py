from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pipeline_declaration import PipelineDeclaration, PipelineDeclarationDict


class UpdatePipelineInput(SdkBaseModel):
    pipeline: PipelineDeclaration


class UpdatePipelineInputDict(TypedDict):
    pipeline: PipelineDeclarationDict
