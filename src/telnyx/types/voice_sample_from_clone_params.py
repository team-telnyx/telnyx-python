# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["VoiceSampleFromCloneParams"]


class VoiceSampleFromCloneParams(TypedDict, total=False):
    voice_clone_id: Required[str]
    """UUID of an uploaded voice clone of this organization."""

    language: str
    """ISO 639-1 language of the audio.

    Defaults to the clone's language; required when the clone's language is `auto`
    or unset.
    """

    name: str
    """Name of the voice sample.

    Must be unique per organization. Defaults to the clone's name.
    """

    ref_text: str
    """Optional exact transcript of the clone's stored audio."""
