# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["TranscriptDeletedWebhookEvent", "Data"]


class Data(BaseModel):
    deleted_at: datetime
    """When the transcript was deleted."""

    segment_count: int
    """Transcript segments removed."""

    session_id: str


class TranscriptDeletedWebhookEvent(BaseModel):
    id: str
    """Unique event id; deduplicate deliveries on it."""

    data: Data

    event: Literal["transcript.deleted"]
    """Event type."""

    occurred_at: datetime
    """When the event occurred."""

    version: str
    """Envelope version."""
