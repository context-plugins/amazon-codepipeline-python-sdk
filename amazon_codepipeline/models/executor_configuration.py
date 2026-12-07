from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_worker_executor_configuration import JobWorkerExecutorConfiguration, JobWorkerExecutorConfigurationDict
from .lambda_executor_configuration import LambdaExecutorConfiguration, LambdaExecutorConfigurationDict


class ExecutorConfiguration(SdkBaseModel):
    lambda_executor_configuration: Optional[LambdaExecutorConfiguration] = Field(
        default=UNSET, alias="lambdaExecutorConfiguration"
    )
    job_worker_executor_configuration: Optional[JobWorkerExecutorConfiguration] = Field(
        default=UNSET, alias="jobWorkerExecutorConfiguration"
    )


class ExecutorConfigurationDict(TypedDict):
    lambda_executor_configuration: NotRequired[LambdaExecutorConfigurationDict]
    job_worker_executor_configuration: NotRequired[JobWorkerExecutorConfigurationDict]
