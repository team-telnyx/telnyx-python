# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from .._models import BaseModel
from .voice_sample_data import VoiceSampleData

__all__ = ["VoiceSampleResponse"]


class VoiceSampleResponse(BaseModel):
    """Response envelope for a single voice sample."""

    data: Optional[VoiceSampleData] = None
    """A reusable reference recording for voice cloning."""
