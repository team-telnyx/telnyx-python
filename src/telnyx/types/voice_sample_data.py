# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["VoiceSampleData"]


class VoiceSampleData(BaseModel):
    """A reusable reference recording for voice cloning."""

    id: Optional[str] = None
    """Unique identifier for the voice sample."""

    created_at: Optional[datetime] = None
    """Timestamp when the voice sample was created."""

    duration_s: Optional[float] = None
    """Duration of the stored audio in seconds (at most 60)."""

    language: Optional[str] = None
    """ISO 639-1 language code of the voice sample."""

    name: Optional[str] = None
    """Name of the voice sample."""

    record_type: Optional[Literal["voice_sample"]] = None
    """Identifies the resource type."""

    ref_text: Optional[str] = None
    """User-supplied transcript of the full sample, if any."""

    size: Optional[int] = None
    """Stored audio size in bytes."""

    source: Optional[Literal["upload", "clone"]] = None
    """
    How the sample was created: `upload` for an uploaded recording, or `clone` when
    rebuilt from a voice clone's stored copy (often only 10 seconds).
    """

    updated_at: Optional[datetime] = None
    """Timestamp when the voice sample was last updated."""
