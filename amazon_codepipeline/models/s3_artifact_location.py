from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3ArtifactLocation(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the S3 bucket."""

    object_key: str = Field(alias="objectKey")
    """The key of the object in the S3 bucket, which uniquely identifies the object in the bucket."""


class S3ArtifactLocationDict(TypedDict):
    bucket_name: str
    object_key: str
