from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type_declaration import ActionTypeDeclaration, ActionTypeDeclarationDict


class GetActionTypeOutput(SdkBaseModel):
    action_type: Optional[ActionTypeDeclaration] = Field(default=UNSET, alias="actionType")


class GetActionTypeOutputDict(TypedDict):
    action_type: NotRequired[ActionTypeDeclarationDict]
