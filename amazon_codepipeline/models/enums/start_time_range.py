from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StartTimeRange(str, Enum):
    """The start time to filter on for the latest execution in the pipeline. Valid options: All Latest"""

    LATEST = "Latest"
    ALL = "All"

    __str__ = str.__str__


StartTimeRangeOrStr: TypeAlias = Annotated[StartTimeRange | str, open_enum_validator(StartTimeRange)]
