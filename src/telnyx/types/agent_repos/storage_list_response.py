# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = ["StorageListResponse", "StorageListResponseData"]


class StorageListResponseData(BaseModel):
    kind: str
    """
    Always `customer`: a bucket in the organization's own Telnyx Cloud Storage
    account.
    """

    bucket: Optional[str] = None
    """The name of the customer bucket; only on the customer form."""

    created_at: Optional[datetime] = None
    """When the customer storage was first set; only on the customer form."""

    created_by: Optional[str] = None
    """
    `service` when Agent Repos created the bucket, or `customer` when the
    organization named one.
    """

    region: Optional[str] = None
    """
    The Telnyx Cloud Storage region of the customer bucket; only on the customer
    form.
    """

    verified_at: Optional[datetime] = None
    """When the bucket last passed the probe; only on the customer form."""


class StorageListResponse(Envelope):
    data: Optional[StorageListResponseData] = None  # type: ignore
