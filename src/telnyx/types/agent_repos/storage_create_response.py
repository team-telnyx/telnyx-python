# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = ["StorageCreateResponse", "StorageCreateResponseData"]


class StorageCreateResponseData(BaseModel):
    kind: str
    """
    Always `customer`: a bucket in the organization's own Telnyx Cloud Storage
    account.
    """

    bucket: Optional[str] = None
    """The name of the customer bucket."""

    created_at: Optional[datetime] = None
    """
    When the customer storage was first set; the same as verified_at on the first
    set.
    """

    created_by: Optional[str] = None
    """
    `service` when Agent Repos created the bucket, or `customer` when the
    organization named one.
    """

    region: Optional[str] = None
    """The Telnyx Cloud Storage region of the customer bucket."""

    verified_at: Optional[datetime] = None
    """When the bucket passed the probe, as the request was handled."""


class StorageCreateResponse(Envelope):
    data: Optional[StorageCreateResponseData] = None  # type: ignore
