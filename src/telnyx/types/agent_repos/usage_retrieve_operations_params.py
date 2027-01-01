# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["UsageRetrieveOperationsParams"]


class UsageRetrieveOperationsParams(TypedDict, total=False):
    from_: Annotated[Union[str, datetime], PropertyInfo(alias="from", format="iso8601")]
    """The start of the range, an RFC 3339 time.

    Defaults to the first day of the current month at 00:00 UTC.
    """

    to: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The end of the range, an RFC 3339 time. Defaults to now."""
