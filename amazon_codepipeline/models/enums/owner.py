from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Owner(str, Enum):
    """The creator of the action being called. There are three valid values for the Owner field in the action category
    section within your pipeline structure: AWS, ThirdParty, and Custom. For more information, see Valid Action Types
    and Providers in CodePipeline ."""

    AWS = "AWS"
    THIRD_PARTY = "ThirdParty"
    CUSTOM = "Custom"

    __str__ = str.__str__


OwnerOrStr: TypeAlias = Annotated[Owner | str, open_enum_validator(Owner)]
