from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerType(str, Enum):
    """The type of change-detection method, command, or user interaction that started a pipeline execution."""

    CREATE_PIPELINE = "CreatePipeline"
    START_PIPELINE_EXECUTION = "StartPipelineExecution"
    POLL_FOR_SOURCE_CHANGES = "PollForSourceChanges"
    WEBHOOK = "Webhook"
    CLOUD_WATCH_EVENT = "CloudWatchEvent"
    PUT_ACTION_REVISION = "PutActionRevision"
    WEBHOOK_V2 = "WebhookV2"
    MANUAL_ROLLBACK = "ManualRollback"
    AUTOMATED_ROLLBACK = "AutomatedRollback"

    __str__ = str.__str__


TriggerTypeOrStr: TypeAlias = Annotated[TriggerType | str, open_enum_validator(TriggerType)]
