# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["MeetingSessionDeleteTranscriptResponse", "Data"]


class Data(BaseModel):
    deleted: Literal[True]
    """Always true: the session has no stored transcript after this call."""

    meeting_session_id: str
    """The account-scoped Meeting Session identifier."""

    segments_deleted: int
    """Transcript segments removed by this call.

    0 when the transcript was already deleted or the bot never joined.
    """

    transcript_deleted_at: datetime
    """When the transcript was deleted. A repeated call returns the original time."""


class MeetingSessionDeleteTranscriptResponse(BaseModel):
    data: Data
