from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .approval_result import ApprovalResult, ApprovalResultDict


class PutApprovalResultInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline that contains the action."""

    stage_name: str = Field(alias="stageName")
    """The name of the stage that contains the action."""

    action_name: str = Field(alias="actionName")
    """The name of the action for which approval is requested."""

    result: ApprovalResult
    token: str
    """The system-generated token used to identify a unique approval request. The token for each open approval request
    can be obtained using the GetPipelineState action. It is used to validate that the approval request corresponding to
    this token is still valid. For a pipeline where the execution mode is set to PARALLEL, the token required to
    approve/reject an approval request as detailed above is not available. Instead, use the externalExecutionId in the
    response output from the ListActionExecutions action as the token in the approval request."""


class PutApprovalResultInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    action_name: str
    result: ApprovalResultDict
    token: str
