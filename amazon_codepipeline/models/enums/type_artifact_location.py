from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeArtifactLocation(str, Enum):
    """The type of artifact in the location."""

    S3 = "S3"

    __str__ = str.__str__


TypeArtifactLocationOrStr: TypeAlias = Annotated[TypeArtifactLocation | str, open_enum_validator(TypeArtifactLocation)]
