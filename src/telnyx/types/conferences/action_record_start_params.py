# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Required, TypedDict

__all__ = ["ActionRecordStartParams"]


class ActionRecordStartParams(TypedDict, total=False):
    format: Required[Literal["wav", "mp3"]]
    """The audio file format used when storing the conference recording.

    Can be either `mp3` or `wav`.
    """

    channels: Literal["single", "dual"]
    """
    When `dual`, final audio file will be stereo recorded with the conference
    creator on the first channel, and the rest on the second channel.
    """

    command_id: str
    """Use this field to avoid duplicate commands.

    Telnyx will ignore any command with the same `command_id` for the same
    `conference_id`.
    """

    custom_file_name: str
    """The custom recording file name to be used instead of the default `call_leg_id`.

    Telnyx will still add a Unix timestamp suffix.
    """

    play_beep: bool
    """If enabled, a beep sound will be played at the start of a recording."""

    redaction: List[Literal["pci", "pii", "phi"]]
    """
    Silences spoken details of the given kinds in the recording: `pci` (card number,
    expiry date, security code), `pii` (personal details such as names, phone
    numbers, addresses and other identifying numbers) and `phi` (health details such
    as medications, doses and conditions). Redaction works on English speech only.
    Redacted recordings are charged at the Deepgram speech-to-text rate.
    """

    region: "ConferenceRegion"
    """Region where the conference data is located.

    Defaults to the region defined in user's data locality settings (Europe or US).
    """

    trim: Literal["trim-silence"]
    """
    When set to `trim-silence`, silence will be removed from the beginning and end
    of the recording.
    """


from .conference_region import ConferenceRegion
