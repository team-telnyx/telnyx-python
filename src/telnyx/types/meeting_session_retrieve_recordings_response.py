# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .meeting_session_recording_export import MeetingSessionRecordingExport

__all__ = ["MeetingSessionRetrieveRecordingsResponse", "Data", "Retention"]


class Data(BaseModel):
    expires_at: Optional[datetime] = None

    type: str

    url: str


class Retention(BaseModel):
    """Automatic deletion state.

    Present only for sessions created with recording_retention.
    """

    delete_after: Optional[datetime] = None
    """When the recording becomes due for deletion.

    Null for an hours policy until the session has ended.
    """

    deleted_at: Optional[datetime] = None
    """When the recording was deleted, or null."""

    status: Literal["scheduled", "deleted", "skipped", "failed"]
    """scheduled: deletion is pending.

    deleted: the recording was deleted, or was already gone. skipped: the session
    produced no recording. failed: deletion was abandoned after retries; see
    failure_reason.
    """

    failure_reason: Optional[str] = None
    """Why deletion was abandoned.

    Present when status is failed. Uses the same values as the
    recording.deletion_failed event.
    """


class MeetingSessionRetrieveRecordingsResponse(BaseModel):
    data: List[Data]
    """
    Temporary download URLs for recordings held by the Meeting service, including
    Zoom and existing Google Meet and Teams recordings. Empty for customer Storage
    exports; use recording_export instead. Choose the download method from these
    fields rather than the platform alone.
    """

    recording_export: Optional[MeetingSessionRecordingExport] = None
    """Customer Storage recording reference.

    Pending is not downloadable; exported means upload was verified; failed is
    terminal. Download with ordinary Storage authorization. No presigned URL is
    returned.
    """

    retention: Optional[Retention] = None
    """Automatic deletion state.

    Present only for sessions created with recording_retention.
    """
