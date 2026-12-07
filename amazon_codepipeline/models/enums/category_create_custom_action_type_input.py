from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryCreateCustomActionTypeInput(str, Enum):
    """The category of the custom action, such as a build action or a test action."""

    SOURCE = "Source"
    BUILD = "Build"
    DEPLOY = "Deploy"
    TEST = "Test"
    INVOKE = "Invoke"
    APPROVAL = "Approval"
    COMPUTE = "Compute"

    __str__ = str.__str__


CategoryCreateCustomActionTypeInputOrStr: TypeAlias = Annotated[
    CategoryCreateCustomActionTypeInput | str, open_enum_validator(CategoryCreateCustomActionTypeInput)
]
