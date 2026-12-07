from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobWorkerExecutorConfiguration(SdkBaseModel):
    polling_accounts: Optional[list[str]] = Field(default=UNSET, alias="pollingAccounts")
    """The accounts in which the job worker is configured and might poll for jobs as part of the action execution."""

    polling_service_principals: Optional[list[str]] = Field(default=UNSET, alias="pollingServicePrincipals")
    """The service Principals in which the job worker is configured and might poll for jobs as part of the action
    execution."""


class JobWorkerExecutorConfigurationDict(TypedDict):
    polling_accounts: NotRequired[list[str]]
    polling_service_principals: NotRequired[list[str]]
