# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = ["WebhookCreateResponse", "WebhookCreateResponseData"]


class WebhookCreateResponseData(BaseModel):
    enabled: Optional[bool] = None
    """Whether delivery is enabled."""

    secret_set: Optional[bool] = None
    """Whether a signing secret is stored; always true in this answer."""

    updated_at: Optional[datetime] = None
    """When the record was written, as the request was handled."""

    url: Optional[str] = None
    """Where events are delivered."""


class WebhookCreateResponse(Envelope):
    data: Optional[WebhookCreateResponseData] = None  # type: ignore
