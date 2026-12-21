# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import FileTypes

__all__ = ["VoiceSampleCreateParams"]


class VoiceSampleCreateParams(TypedDict, total=False):
    audio_file: Required[FileTypes]
    """Reference audio file.

    Supported formats: WAV, MP3, FLAC, OGG, M4A. Maximum size: 20MB. Trimmed to 60
    seconds.
    """

    language: Required[str]
    """ISO 639-1 language spoken in the sample (for example `en` or `ar`).

    Must be supported by at least one voice clone model. A regional code such as
    `en-US` is stored as its base code (`en`); each voice clone maps it to its
    model's form.
    """

    name: Required[str]
    """Name of the voice sample.

    Must not be blank and must be unique per organization.
    """

    ref_text: str
    """Optional exact transcript of the uploaded audio."""
