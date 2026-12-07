from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_key import EncryptionKey, EncryptionKeyDict


class ArtifactStore(SdkBaseModel):
    type_: Literal["S3"] = Field(default="S3", alias="type")
    """The type of the artifact store, such as S3."""

    location: str
    """The S3 bucket used for storing the artifacts for a pipeline. You can specify the name of an S3 bucket but not a
    folder in the bucket. A folder to contain the pipeline artifacts is created for you based on the name of the
    pipeline. You can use any S3 bucket in the same Amazon Web Services Region as the pipeline to store your pipeline
    artifacts."""

    encryption_key: Optional[EncryptionKey] = Field(default=UNSET, alias="encryptionKey")


class ArtifactStoreDict(TypedDict):
    type_: Literal["S3"]
    location: str
    encryption_key: NotRequired[EncryptionKeyDict]
