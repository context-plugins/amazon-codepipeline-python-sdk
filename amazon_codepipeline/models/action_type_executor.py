from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_action_type_executor import TypeActionTypeExecutorOrStr
from .executor_configuration import ExecutorConfiguration, ExecutorConfigurationDict


class ActionTypeExecutor(SdkBaseModel):
    configuration: ExecutorConfiguration
    type_: TypeActionTypeExecutorOrStr = Field(alias="type")
    """The integration model used to create and update the action type, Lambda or JobWorker."""

    policy_statements_template: Optional[str] = Field(default=UNSET, alias="policyStatementsTemplate")
    """The policy statement that specifies the permissions in the CodePipeline customer account that are needed to
    successfully run an action. To grant permission to another account, specify the account ID as the Principal, a
    domain-style identifier defined by the service, for example codepipeline.amazonaws.com. The size of the passed JSON
    policy document cannot exceed 2048 characters."""

    job_timeout: Optional[int] = Field(default=UNSET, alias="jobTimeout")
    """The timeout in seconds for the job. An action execution can have multiple jobs. This is the timeout for a single
    job, not the entire action execution."""


class ActionTypeExecutorDict(TypedDict):
    configuration: ExecutorConfigurationDict
    type_: TypeActionTypeExecutorOrStr
    policy_statements_template: NotRequired[str]
    job_timeout: NotRequired[int]
