from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PipelineType(str, Enum):
    """CodePipeline provides the following pipeline types, which differ in characteristics and price, so that you can
    tailor your pipeline features and cost to the needs of your applications. V1 type pipelines have a JSON structure
    that contains standard pipeline, stage, and action-level parameters. V2 type pipelines have the same structure as a
    V1 type, along with additional parameters for release safety and trigger configuration. Including V2 parameters,
    such as triggers on Git tags, in the pipeline JSON when creating or updating a pipeline will result in the pipeline
    having the V2 type of pipeline"""

    V1 = "V1"
    V2 = "V2"

    __str__ = str.__str__


PipelineTypeOrStr: TypeAlias = Annotated[PipelineType | str, open_enum_validator(PipelineType)]
