from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_declaration import ActionDeclaration, ActionDeclarationDict
from .before_entry_conditions import BeforeEntryConditions, BeforeEntryConditionsDict
from .blocker_declaration import BlockerDeclaration, BlockerDeclarationDict
from .failure_conditions import FailureConditions, FailureConditionsDict
from .success_conditions import SuccessConditions, SuccessConditionsDict


class StageDeclaration(SdkBaseModel):
    name: str
    """The name of the stage."""

    blockers: Optional[list[BlockerDeclaration]] = UNSET
    """Reserved for future use."""

    actions: list[ActionDeclaration]
    """The actions included in a stage."""

    on_failure: Optional[FailureConditions] = Field(default=UNSET, alias="onFailure")
    on_success: Optional[SuccessConditions] = Field(default=UNSET, alias="onSuccess")
    before_entry: Optional[BeforeEntryConditions] = Field(default=UNSET, alias="beforeEntry")


class StageDeclarationDict(TypedDict):
    name: str
    blockers: NotRequired[list[BlockerDeclarationDict]]
    actions: list[ActionDeclarationDict]
    on_failure: NotRequired[FailureConditionsDict]
    on_success: NotRequired[SuccessConditionsDict]
    before_entry: NotRequired[BeforeEntryConditionsDict]
