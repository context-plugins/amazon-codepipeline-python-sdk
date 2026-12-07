from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitionType(str, Enum):
    """Specifies whether artifacts are prevented from transitioning into the stage and being processed by the actions in
    that stage (inbound), or prevented from transitioning from the stage after they have been processed by the actions
    in that stage (outbound)."""

    INBOUND = "Inbound"
    OUTBOUND = "Outbound"

    __str__ = str.__str__


TransitionTypeOrStr: TypeAlias = Annotated[TransitionType | str, open_enum_validator(TransitionType)]
