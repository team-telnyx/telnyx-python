# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = [
    "UsageRetrieveOperationsResponse",
    "UsageRetrieveOperationsResponseData",
    "UsageRetrieveOperationsResponseDataOperations",
]


class UsageRetrieveOperationsResponseDataOperations(BaseModel):
    """One count per billable operation kind."""

    token: Optional[int] = None
    """How often a token operation was counted in the range."""

    clone: Optional[int] = None
    """How often a repository was cloned in the range."""

    create: Optional[int] = None
    """How often a repository was created in the range."""

    delete: Optional[int] = None
    """How often a repository was deleted in the range."""

    fetch: Optional[int] = None
    """How often objects were fetched in the range."""

    fork: Optional[int] = None
    """How often a repository was forked in the range."""

    import_: Optional[int] = FieldInfo(alias="import", default=None)
    """How often an import ran in the range."""

    push: Optional[int] = None
    """How often a pack was pushed in the range."""

    read: Optional[int] = None
    """How often an object was read in the range."""


class UsageRetrieveOperationsResponseData(BaseModel):
    from_: Optional[datetime] = FieldInfo(alias="from", default=None)
    """
    The start of the range that was answered, as the query asked or as the default
    filled it in.
    """

    operations: Optional[UsageRetrieveOperationsResponseDataOperations] = None
    """One count per billable operation kind."""

    to: Optional[datetime] = None
    """The end of the range that was answered."""


class UsageRetrieveOperationsResponse(Envelope):
    data: Optional[UsageRetrieveOperationsResponseData] = None  # type: ignore
