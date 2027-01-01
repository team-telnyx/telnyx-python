# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = ["WebhookDeliverResponse", "WebhookDeliverResponseData"]


class WebhookDeliverResponseData(BaseModel):
    cursor: Optional[str] = None
    """Where the run stopped; empty when there were no events."""

    delivered: Optional[int] = None
    """How many events were delivered."""

    failed: Optional[int] = None
    """How many events failed to be delivered."""


class WebhookDeliverResponse(Envelope):
    data: Optional[WebhookDeliverResponseData] = None  # type: ignore
