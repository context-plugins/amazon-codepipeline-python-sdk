from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EncryptionKey(SdkBaseModel):
    id: str
    """The ID used to identify the key. For an Amazon Web Services KMS key, you can use the key ID, the key ARN, or the
    alias ARN. Aliases are recognized only in the account that created the KMS key. For cross-account actions, you can
    only use the key ID or key ARN to identify the key. Cross-account actions involve using the role from the other
    account (AccountB), so specifying the key ID will use the key from the other account (AccountB)."""

    type_: Literal["KMS"] = Field(default="KMS", alias="type")
    """The type of encryption key, such as an Amazon Web Services KMS key. When creating or updating a pipeline, the
    value must be set to 'KMS'."""


class EncryptionKeyDict(TypedDict):
    id: str
    type_: Literal["KMS"]
