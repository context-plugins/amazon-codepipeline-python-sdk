from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RevisionType(str, Enum):
    """The type of source revision, based on the source provider. For example, the revision type for the CodeCommit
    action provider is the commit ID."""

    COMMIT_ID = "COMMIT_ID"
    IMAGE_DIGEST = "IMAGE_DIGEST"
    S3_OBJECT_VERSION_ID = "S3_OBJECT_VERSION_ID"
    S3_OBJECT_KEY = "S3_OBJECT_KEY"

    __str__ = str.__str__


RevisionTypeOrStr: TypeAlias = Annotated[RevisionType | str, open_enum_validator(RevisionType)]
