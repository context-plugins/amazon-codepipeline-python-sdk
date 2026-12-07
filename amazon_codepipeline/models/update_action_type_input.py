from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action_type_declaration import ActionTypeDeclaration, ActionTypeDeclarationDict


class UpdateActionTypeInput(SdkBaseModel):
    action_type: ActionTypeDeclaration = Field(alias="actionType")


class UpdateActionTypeInputDict(TypedDict):
    action_type: ActionTypeDeclarationDict
