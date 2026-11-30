# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["RecordingDeletedWebhookEvent", "Data"]


class Data(BaseModel):
    delete_after: datetime
    """When the recording became due for deletion."""

    deleted_at: datetime
    """When the deletion completed."""

    reason: Literal["retention"]

    session_id: str


class RecordingDeletedWebhookEvent(BaseModel):
    id: str
    """Unique event id; deduplicate deliveries on it."""

    data: Data

    event: Literal["recording.deleted"]
    """Event type."""

    occurred_at: datetime
    """When the event occurred."""

    version: str
    """Envelope version."""
