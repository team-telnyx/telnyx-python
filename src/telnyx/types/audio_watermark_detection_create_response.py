# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AudioWatermarkDetectionCreateResponse", "Data", "DataAudio", "DataChannel"]


class DataAudio(BaseModel):
    """What was read."""

    channels: int
    """Number of channels read."""

    duration_millis: int
    """Duration of the audio, in milliseconds."""

    format: str
    """
    Container format of the file as detected, in lower case: for example `wav`,
    `mp3`, `flac`, `ogg` or `aiff`. On the WebSocket stream, the `format` query
    parameter.
    """

    sample_rate: int
    """Sample rate the audio was read at, in Hz.

    It is the file's own rate from 8000 to 48000, and 24000 for files resampled from
    a rate outside that range.
    """


class DataChannel(BaseModel):
    channel: int
    """Zero-based channel index."""

    watermark_detected: bool
    """`true` when the watermark was read on this channel."""


class Data(BaseModel):
    """The result of one watermark detection."""

    id: str
    """Unique identifier of this detection.

    Detections are not stored, so it cannot be retrieved later; quote it when you
    contact support.
    """

    audio: DataAudio
    """What was read."""

    channels: List[DataChannel]
    """The result for each channel of the audio, in channel order."""

    confidence: Literal["high", "medium", "low"]
    """How much to rely on `watermark_detected`.

    When a watermark was detected, the confidence of the best channel; otherwise the
    confidence of the least certain channel.

    - `high`: the watermark read directly; or no watermark and no sign of one in at
      least 20 seconds of audio, or in a channel of digital silence.
    - `medium`: the watermark read only after a wider search, for example after
      skipping unmarked stretches; or no watermark and no sign of one in less than
      20 seconds of audio.
    - `low`: no watermark could be read, but the audio shows signs of one (for
      example, marked audio too damaged by compression to read); or less than 2
      seconds of audio.
    """

    created_at: datetime
    """ISO 8601 timestamp of the detection, in UTC with millisecond precision."""

    record_type: Literal["audio_watermark_detection"]
    """Identifies the type of the resource."""

    watermark_detected: bool
    """`true` when the Telnyx TTS watermark was read on at least one channel.

    A `true` result is very unlikely to be wrong: the watermark carries a checksum
    that must match. `false` means no watermark was read; it does not prove the
    audio is not synthetic.
    """


class AudioWatermarkDetectionCreateResponse(BaseModel):
    data: Data
    """The result of one watermark detection."""
