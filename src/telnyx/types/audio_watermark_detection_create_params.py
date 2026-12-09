# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import FileTypes

__all__ = ["AudioWatermarkDetectionCreateParams"]


class AudioWatermarkDetectionCreateParams(TypedDict, total=False):
    file: Required[FileTypes]
    """
    The audio file: WAV (PCM, µ-law, A-law, float), MP3, FLAC, OGG (Vorbis or Opus)
    or AIFF, up to 8 channels, 100 MB and 60 minutes per channel. Send each call leg
    on its own channel when you have them: a mono mix of both parties reads less
    reliably.
    """
