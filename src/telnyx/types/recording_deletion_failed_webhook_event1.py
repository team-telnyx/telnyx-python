# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["RecordingDeletionFailedWebhookEvent", "Data"]


class Data(BaseModel):
    delete_after: datetime
    """When the recording became due for deletion."""

    failure_reason: Literal[
        "provider_error_4xx",
        "provider_error_5xx",
        "provider_error_network",
        "provider_deletion_unsupported",
        "storage_access_denied",
        "storage_unavailable",
        "storage_not_configured",
        "recording_lookup_unavailable",
        "export_pending",
        "object_changed",
        "unexpected_object_key",
        "service_destination_unsupported",
    ]

    reason: Literal["retention"]

    session_id: str


class RecordingDeletionFailedWebhookEvent(BaseModel):
    id: str
    """Unique event id; deduplicate deliveries on it."""

    data: Data

    event: Literal["recording.deletion_failed"]
    """Event type."""

    occurred_at: datetime
    """When the event occurred."""

    version: str
    """Envelope version."""
