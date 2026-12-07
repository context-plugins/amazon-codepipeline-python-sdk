from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LambdaExecutorConfiguration(SdkBaseModel):
    lambda_function_arn: str = Field(alias="lambdaFunctionArn")
    """The ARN of the Lambda function used by the action engine."""


class LambdaExecutorConfigurationDict(TypedDict):
    lambda_function_arn: str
