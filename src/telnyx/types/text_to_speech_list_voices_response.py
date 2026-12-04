# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from .._models import BaseModel

__all__ = ["TextToSpeechListVoicesResponse", "Voice"]


class Voice(BaseModel):
    """A voice available for text-to-speech synthesis."""

    id: Optional[str] = None
    """Voice identifier."""

    accent: Optional[str] = None
    """Accent label, e.g. `New Zealand`, `American`, `British`. Omitted when unknown."""

    gender: Optional[str] = None
    """Voice gender."""

    hosted: Optional[bool] = None
    """
    Whether this voice runs on Telnyx-hosted infrastructure (`true`) or is provided
    by a third-party vendor (`false`).
    """

    language: Optional[str] = None
    """Language or locale code, e.g. `en`, `en-US`, `en-NZ`, `hi-IN`."""

    name: Optional[str] = None
    """Voice name."""

    provider: Optional[str] = None
    """The TTS provider."""


class TextToSpeechListVoicesResponse(BaseModel):
    """List of available voices."""

    voices: Optional[List[Voice]] = None
