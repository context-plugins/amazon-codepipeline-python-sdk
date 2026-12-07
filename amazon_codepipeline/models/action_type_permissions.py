from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionTypePermissions(SdkBaseModel):
    allowed_accounts: list[str] = Field(alias="allowedAccounts")
    """A list of Amazon Web Services account IDs with access to use the action type in their pipelines."""


class ActionTypePermissionsDict(TypedDict):
    allowed_accounts: list[str]
