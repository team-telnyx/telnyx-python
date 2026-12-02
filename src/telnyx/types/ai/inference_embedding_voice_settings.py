# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, TypeAlias

from ..._models import BaseModel

__all__ = [
    "InferenceEmbeddingVoiceSettings",
    "BackgroundAudio",
    "BackgroundAudioPredefinedMedia",
    "BackgroundAudioMediaURL",
    "BackgroundAudioMediaName",
    "ToolCallAudio",
    "ToolCallAudioPredefinedMedia",
    "ToolCallAudioMediaURL",
]


class BackgroundAudioPredefinedMedia(BaseModel):
    type: Literal["predefined_media"]
    """Select from predefined media options."""

    value: Literal["silence", "office"]
    """The predefined media to use. `silence` disables background audio."""

    volume: Optional[float] = None
    """Volume level for the predefined background audio.

    Supports values from 0.1 to 1.0 in 0.1 increments.
    """


class BackgroundAudioMediaURL(BaseModel):
    type: Literal["media_url"]
    """Provide a direct URL to an MP3 file. The audio will loop during the call."""

    value: str
    """HTTPS URL to an MP3 file."""


class BackgroundAudioMediaName(BaseModel):
    type: Literal["media_name"]
    """Reference a previously uploaded media by its name from Telnyx Media Storage."""

    value: str
    """
    The `name` of a media asset created via
    [Media Storage API](https://developers.telnyx.com/api/media-storage/create-media-storage).
    The audio will loop during the call.
    """


BackgroundAudio: TypeAlias = Union[BackgroundAudioPredefinedMedia, BackgroundAudioMediaURL, BackgroundAudioMediaName]


class ToolCallAudioPredefinedMedia(BaseModel):
    type: Literal["predefined_media"]
    """Select from predefined media options."""

    value: Literal["typing"]
    """The predefined media to use. `typing` plays a keyboard typing sound."""

    volume: Optional[float] = None
    """Volume level for the predefined media.

    Supports values from 0.0 to 1.0 in 0.1 increments. `0.0` plays no sound.
    """


class ToolCallAudioMediaURL(BaseModel):
    type: Literal["media_url"]
    """Provide a direct URL to an MP3 file. The audio loops while the tool runs."""

    value: str
    """HTTPS URL to an MP3 file."""


ToolCallAudio: TypeAlias = Union[ToolCallAudioPredefinedMedia, ToolCallAudioMediaURL, None]


class InferenceEmbeddingVoiceSettings(BaseModel):
    voice: str
    """The voice to be used by the voice assistant.

    Check the full list of
    [available voices](https://developers.telnyx.com/docs/voice/tts/available-voices)
    via our voices API. To use ElevenLabs, you must reference your ElevenLabs API
    key as an integration secret under the `api_key_ref` field. See
    [integration secrets documentation](https://developers.telnyx.com/api-reference/integration-secrets/create-a-secret)
    for details. For Telnyx voices, use `Telnyx.<model_id>.<voice_id>` (e.g.
    Telnyx.KokoroTTS.af_heart). For Soniox voices, use `Soniox.tts-rt-v2.<voice_id>`
    (e.g. Soniox.tts-rt-v2.Emma); every Soniox voice speaks all supported languages.
    For ElevenLabs voices, use `ElevenLabs.<model_id>.<voice_id>` (e.g.
    `ElevenLabs.eleven_flash_v2_5.cgSgspJ2msm6clMCkdW9`), with the `ElevenLabs`
    prefix written exactly as shown. The voice must exist in the ElevenLabs account
    behind `api_key_ref`, and `<model_id>` must be a model that voice supports: list
    the exact identifiers with the
    [Voices API](https://developers.telnyx.com/api-reference/text-to-speech-commands/list-available-voices)
    by passing `provider=elevenlabs` and your ElevenLabs API key. Voices that list
    no models, such as instant clones and designed voices, also accept
    `ElevenLabs.<voice_id>`, which uses ElevenLabs' default model. With `eleven_v3`
    and `eleven_v4` models only `temperature` is applied; `similarity_boost`,
    `style`, `use_speaker_boost` and `voice_speed` have no effect. The voice portion
    of the identifier supports
    [dynamic variables](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables)
    using mustache syntax (e.g. `Telnyx.Ultra.{{voice_id}}`). The variable is
    resolved at call time from your dynamic variables webhook, allowing you to
    select the voice dynamically per call.
    """

    api_key_ref: Optional[str] = None
    """
    The `identifier` for an integration secret
    [/v2/integration_secrets](https://developers.telnyx.com/api-reference/integration-secrets/create-a-secret)
    that refers to your ElevenLabs API key. Warning: Free plans are unlikely to work
    with this integration.
    """

    background_audio: Optional[BackgroundAudio] = None
    """Optional background audio to play on the call.

    Use a predefined media bed, or supply a looped MP3 URL. If a media URL is chosen
    in the portal, customers can preview it before saving.
    """

    expressive_mode: Optional[bool] = None
    """Enables emotionally expressive speech using SSML emotion tags.

    When enabled, the assistant uses audio tags like angry, excited, content, and
    sad to add emotional nuance. Only supported for Telnyx Ultra voices.
    """

    language: Optional[str] = None
    """Two-letter ISO 639-1 code of the language the voice speaks, for example `es`.

    Only applicable to Soniox voices, which speak every language of their model.
    When unset, the voice speaks English.
    """

    language_boost: Optional[
        Literal[
            "auto",
            "Chinese",
            "Chinese,Yue",
            "English",
            "Arabic",
            "Russian",
            "Spanish",
            "French",
            "Portuguese",
            "German",
            "Turkish",
            "Dutch",
            "Ukrainian",
            "Vietnamese",
            "Indonesian",
            "Japanese",
            "Italian",
            "Korean",
            "Thai",
            "Polish",
            "Romanian",
            "Greek",
            "Czech",
            "Finnish",
            "Hindi",
            "Bulgarian",
            "Danish",
            "Hebrew",
            "Malay",
            "Persian",
            "Slovak",
            "Swedish",
            "Croatian",
            "Filipino",
            "Hungarian",
            "Norwegian",
            "Slovenian",
            "Catalan",
            "Nynorsk",
            "Tamil",
            "Afrikaans",
        ]
    ] = None
    """
    Enhances recognition for specific languages and dialects during MiniMax TTS
    synthesis. Default is null (no boost). Set to 'auto' for automatic language
    detection. Only applicable when using MiniMax voices.
    """

    similarity_boost: Optional[float] = None
    """
    Determines how closely the AI should adhere to the original voice when
    attempting to replicate it. Only applicable when using ElevenLabs.
    """

    style: Optional[float] = None
    """Determines the style exaggeration of the voice.

    Amplifies speaker style but consumes additional resources when set above 0. Only
    applicable when using ElevenLabs.
    """

    temperature: Optional[float] = None
    """Determines how stable the voice is and the randomness between each generation.

    Lower values create a broader emotional range; higher values produce more
    consistent, monotonous output. Only applicable when using ElevenLabs, where it
    sets the voice's stability. When unset, the stability saved on the voice in your
    ElevenLabs account applies.
    """

    tool_call_audio: Optional[ToolCallAudio] = None
    """
    Optional sound played to the caller while the assistant runs a tool (for example
    a webhook or MCP tool). It replaces the background audio until the tool
    responds, then the background audio resumes. Defaults to null, which plays no
    sound; send `null` on update to clear it. Not played in conference calls.
    """

    use_speaker_boost: Optional[bool] = None
    """Amplifies similarity to the original speaker voice.

    Increases computational load and latency slightly. Only applicable when using
    ElevenLabs.
    """

    voice_speed: Optional[float] = None
    """The speed of the voice in the range [0.6, 1.5].

    1.0 is the default speed. Larger numbers make the voice faster, smaller numbers
    make it slower. Applies to Telnyx `Ultra` voices; values outside this range are
    rejected by the synthesis engine. Soniox voices support a speed range of 0.7 to
    1.3. For ElevenLabs voices this sets the ElevenLabs speed, limited to 0.7 to
    1.2: values outside that range are clamped to the nearest bound.
    """
