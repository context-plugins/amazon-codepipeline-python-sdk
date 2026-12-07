from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.owner import OwnerOrStr


class ActionTypeId(SdkBaseModel):
    category: CategoryOrStr
    """A category defines what kind of action can be taken in the stage, and constrains the provider type for the
    action. Valid categories are limited to one of the following values. Source Build Test Deploy Invoke Approval
    Compute"""

    owner: OwnerOrStr
    """The creator of the action being called. There are three valid values for the Owner field in the action category
    section within your pipeline structure: AWS, ThirdParty, and Custom. For more information, see Valid Action Types
    and Providers in CodePipeline ."""

    provider: str
    """The provider of the service being called by the action. Valid providers are determined by the action category.
    For example, an action in the Deploy category type might have a provider of CodeDeploy, which would be specified as
    CodeDeploy. For more information, see Valid Action Types and Providers in CodePipeline ."""

    version: str
    """A string that describes the action version."""


class ActionTypeIdDict(TypedDict):
    category: CategoryOrStr
    owner: OwnerOrStr
    provider: str
    version: str
