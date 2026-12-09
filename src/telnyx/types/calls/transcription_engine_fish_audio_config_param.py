# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from ..._types import SequenceNotStr

__all__ = ["TranscriptionEngineFishAudioConfigParam"]


class TranscriptionEngineFishAudioConfigParam(TypedDict, total=False):
    keyterms: SequenceNotStr[str]
    """Key terms to boost during recognition, such as product names or acronyms.

    At most 12 terms of at most 32 bytes each (UTF-8); more terms, or a longer term,
    return 422.
    """

    language: str
    """
    The language of the audio to be transcribed: `auto` (the default, also applied
    when `language` is omitted) or one of `ar`, `cs`, `da`, `de`, `el`, `en`, `es`,
    `fa`, `fi`, `fr`, `hi`, `hu`, `id`, `it`, `ja`, `ko`, `mk`, `ms`, `nl`, `pl`,
    `pt`, `ro`, `ru`, `sv`, `th`, `tl`, `tr`, `vi`, `zh`. A regional tag is reduced
    to its base code (`en-US` becomes `en`, `es-ES` becomes `es`), and `fil` or
    `fil-PH` becomes `tl`. Any other value returns 422. Fish Audio detects the
    language of each turn and takes no language hint, so a code does not change
    recognition.
    """

    transcription_engine: Literal["FishAudio"]
    """Engine identifier for Fish Audio transcription service"""

    transcription_model: Literal["fish/transcribe-stream-2"]
    """The model to use for transcription.

    `fish/transcribe-stream-2` is a vendor-hosted streaming model that delivers
    transcripts per turn of speech.
    """
