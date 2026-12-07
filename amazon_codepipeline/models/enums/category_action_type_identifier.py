from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryActionTypeIdentifier(str, Enum):
    """Defines what kind of action can be taken in the stage, one of the following: Source Build Test Deploy Approval
    Invoke"""

    SOURCE = "Source"
    BUILD = "Build"
    DEPLOY = "Deploy"
    TEST = "Test"
    INVOKE = "Invoke"
    APPROVAL = "Approval"
    COMPUTE = "Compute"

    __str__ = str.__str__


CategoryActionTypeIdentifierOrStr: TypeAlias = Annotated[
    CategoryActionTypeIdentifier | str, open_enum_validator(CategoryActionTypeIdentifier)
]
