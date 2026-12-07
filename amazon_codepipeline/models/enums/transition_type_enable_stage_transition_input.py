from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitionTypeEnableStageTransitionInput(str, Enum):
    """Specifies whether artifacts are allowed to enter the stage and be processed by the actions in that stage
    (inbound) or whether already processed artifacts are allowed to transition to the next stage (outbound)."""

    INBOUND = "Inbound"
    OUTBOUND = "Outbound"

    __str__ = str.__str__


TransitionTypeEnableStageTransitionInputOrStr: TypeAlias = Annotated[
    TransitionTypeEnableStageTransitionInput | str, open_enum_validator(TransitionTypeEnableStageTransitionInput)
]
