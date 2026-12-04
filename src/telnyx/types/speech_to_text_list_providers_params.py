# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypedDict

__all__ = ["SpeechToTextListProvidersParams"]


class SpeechToTextListProvidersParams(TypedDict, total=False):
    provider: Union[
        Literal[
            "deepgram",
            "speechmatics",
            "assemblyai",
            "xai",
            "soniox",
            "parakeet",
            "humain",
            "reson8",
            "fish",
            "cohere",
            "azure",
            "openai",
            "google",
            "telnyx",
        ],
        str,
    ]
    """
    Filter to entries for a specific STT provider: a built-in provider, or the name
    of a community STT engine your organization can use. The built-in values mirror
    the providers advertised across the speech-to-text spec (including `google` and
    `telnyx`, which are accepted as WebSocket transcription engines). A provider
    that has no models currently registered for any service type, or a name that
    matches no engine you can use, returns an empty `data` array rather than an
    error.
    """

    service_type: "SttServiceType"
    """Filter to entries that support the given service type.

    For backward compatibility with the values that briefly shipped before the
    product-aligned rename, the legacy aliases `file_transcription`,
    `in_call_transcription`, and `ai_assistant_transcription` are silently accepted
    and normalized to `file_based`, `in_call`, and `ai_assistant` respectively. The
    response always emits the canonical (post-rename) values.
    """


from .stt_service_type import SttServiceType
