from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryDeleteCustomActionTypeInput(str, Enum):
    """The category of the custom action that you want to delete, such as source or deploy."""

    SOURCE = "Source"
    BUILD = "Build"
    DEPLOY = "Deploy"
    TEST = "Test"
    INVOKE = "Invoke"
    APPROVAL = "Approval"
    COMPUTE = "Compute"

    __str__ = str.__str__


CategoryDeleteCustomActionTypeInputOrStr: TypeAlias = Annotated[
    CategoryDeleteCustomActionTypeInput | str, open_enum_validator(CategoryDeleteCustomActionTypeInput)
]
