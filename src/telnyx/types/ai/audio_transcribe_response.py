# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ..._models import BaseModel
from .audio_transcription_response_word import AudioTranscriptionResponseWord

__all__ = ["AudioTranscribeResponse", "Segment"]


class Segment(BaseModel):
    id: float
    """Unique identifier of the segment."""

    end: float
    """End time of the segment in seconds."""

    start: float
    """Start time of the segment in seconds."""

    text: str
    """Text content of the segment."""

    channel: Optional[int] = None
    """Zero-indexed audio channel of this segment.

    Returned by the `deepgram/*` models when `multichannel` is enabled via
    `model_config` and the file has more than one channel. Segments from all
    channels are merged in one list ordered by start time.
    """

    speakers: Optional[List[int]] = None
    """Speaker indices heard in this segment.

    Returned by the `deepgram/*` models, `reson8/prerecorded`,
    `fish/transcribe-2-pro`, and the Parakeet models when `diarize` is enabled via
    `model_config`. With `multichannel`, speakers are numbered per channel from 0,
    so identify a speaker by (`channel`, speaker).
    """

    words: Optional[List[AudioTranscriptionResponseWord]] = None
    """Word-level timing detail for this segment.

    Returned by the `deepgram/*` models when word-level output is enabled via
    `model_config`, and by `reson8/prerecorded` and `fish/transcribe-2-pro`.
    """


class AudioTranscribeResponse(BaseModel):
    """Response fields vary by model.

    `distil-whisper/distil-large-v2` returns `text`, `duration`, and `segments` in `verbose_json` mode. `openai/whisper-large-v3-turbo` returns `text` only. The `deepgram/*` models return `text` and, depending on `model_config`, may include `words` with per-word timestamps and speaker labels. The Parakeet models (`nvidia/parakeet-v3`, `omi-health/omi-med-stt-v1`) return `text` only; with `diarize`, in `verbose_json` mode, they also return `duration` and one segment per speaker turn with `words` and speaker labels. `reson8/prerecorded` returns `text` and, in `verbose_json` mode, `duration` and `segments` with `words`; with `diarize`, one segment per speaker turn with speaker labels. `fish/transcribe-2-pro` returns the same shape as `reson8/prerecorded`.
    """

    text: str
    """The transcribed text for the audio file."""

    duration: Optional[float] = None
    """The duration of the audio file in seconds.

    Returned by `distil-whisper/distil-large-v2`, the `deepgram/*` models,
    `reson8/prerecorded`, and `fish/transcribe-2-pro` when `response_format` is
    `verbose_json`. Not returned by `openai/whisper-large-v3-turbo`.
    """

    segments: Optional[List[Segment]] = None
    """Segments of the transcribed text and their corresponding details.

    Returned by `distil-whisper/distil-large-v2`, the `deepgram/*` models,
    `reson8/prerecorded`, `fish/transcribe-2-pro`, and the Parakeet models with
    `diarize` when `response_format` is `verbose_json`; Deepgram,
    `reson8/prerecorded`, `fish/transcribe-2-pro`, and Parakeet segments also carry
    nested `words`, and `speakers` when diarized. Not returned by
    `openai/whisper-large-v3-turbo`.
    """

    words: Optional[List[AudioTranscriptionResponseWord]] = None
    """Word-level timestamps and optional speaker labels.

    Only returned by the `deepgram/*` models when word-level output is enabled via
    `model_config`.
    """
