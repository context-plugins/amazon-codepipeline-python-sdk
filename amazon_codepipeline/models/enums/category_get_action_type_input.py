from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryGetActionTypeInput(str, Enum):
    """Defines what kind of action can be taken in the stage. The following are the valid values: Source Build Test
    Deploy Approval Invoke Compute"""

    SOURCE = "Source"
    BUILD = "Build"
    DEPLOY = "Deploy"
    TEST = "Test"
    INVOKE = "Invoke"
    APPROVAL = "Approval"
    COMPUTE = "Compute"

    __str__ = str.__str__


CategoryGetActionTypeInputOrStr: TypeAlias = Annotated[
    CategoryGetActionTypeInput | str, open_enum_validator(CategoryGetActionTypeInput)
]
