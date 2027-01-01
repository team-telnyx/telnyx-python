# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = ["ConversationRelayBackgroundAudioParam", "PredefinedMedia", "MediaURL", "MediaName"]


class PredefinedMedia(TypedDict, total=False):
    type: Required[Literal["predefined_media"]]
    """Select from predefined media options."""

    value: Required[Literal["office", "silence"]]
    """The predefined media to use. `silence` plays no background audio."""

    volume: float
    """
    Volume level for the predefined background audio, from 0.0 to 1.0 in 0.1
    increments. `0.0` plays silence.
    """


class MediaURL(TypedDict, total=False):
    type: Required[Literal["media_url"]]
    """Provide a direct URL to an audio file.

    The audio loops during the relay session.
    """

    value: Required[str]
    """Absolute HTTP(S) URL of an MP3 or WAV file."""


class MediaName(TypedDict, total=False):
    type: Required[Literal["media_name"]]
    """Reference a previously uploaded media by its name from Telnyx Media Storage."""

    value: Required[str]
    """
    The `media_name` of a media asset created with the
    [Media Storage API](/api-reference/media-storage-api/upload-media). The audio
    loops during the relay session.
    """


ConversationRelayBackgroundAudioParam: TypeAlias = Union[PredefinedMedia, MediaURL, MediaName]
