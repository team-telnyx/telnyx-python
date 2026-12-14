# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from ..._models import BaseModel

__all__ = [
    "InferenceEmbeddingVoiceSettings",
    "BackgroundAudio",
    "BackgroundAudioPredefinedMedia",
    "BackgroundAudioMediaURL",
    "BackgroundAudioMediaName",
    "LanguageVoice",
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


class LanguageVoice(BaseModel):
    """Voice settings the assistant switches to when the caller's language is detected.

    Fields left unset are inherited from the parent voice_settings.
    """

    language: str
    """Two-letter ISO 639-1 code of the detected language this entry applies to (e.g.

    `es`). Also the synthesis language for Soniox and AssemblyAI voices.
    """

    voice: str
    """Voice to speak with, in the same format as voice_settings.voice.

    Cannot use OpenAI Live, PersonaPlex, NemotronLabs VoiceChat, or Grok voices.
    """

    api_key_ref: Optional[str] = None
    """
    The `identifier` for an integration secret that refers to this entry's voice
    provider API key, when the entry uses a different provider key than the parent
    voice settings. Blank or null inherits the parent key.
    """

    expressive_mode: Optional[bool] = None
    """Expressive Mode for the entry's voice, as in voice_settings.expressive_mode.

    Only supported for Telnyx Ultra and xAI voices.
    """

    language_boost: Optional[
        Literal[
            "auto",
            "Afrikaans",
            "Arabic",
            "Bengali",
            "Bulgarian",
            "Catalan",
            "Chinese",
            "Chinese,Yue",
            "Croatian",
            "Czech",
            "Danish",
            "Dutch",
            "English",
            "Filipino",
            "Finnish",
            "French",
            "Georgian",
            "German",
            "Greek",
            "Gujarati",
            "Hebrew",
            "Hindi",
            "Hungarian",
            "Indonesian",
            "Italian",
            "Japanese",
            "Kannada",
            "Korean",
            "Malay",
            "Malayalam",
            "Marathi",
            "Māori",
            "Norwegian",
            "Nynorsk",
            "Persian",
            "Polish",
            "Portuguese",
            "Punjabi",
            "Romanian",
            "Russian",
            "Slovak",
            "Slovenian",
            "Spanish",
            "Swedish",
            "Tagalog",
            "Tamil",
            "Telugu",
            "Thai",
            "Turkish",
            "Ukrainian",
            "Vietnamese",
            "bg-BG",
            "bn-IN",
            "cs-CZ",
            "da-DK",
            "de-DE",
            "el-GR",
            "en-AU",
            "en-CA",
            "en-GB",
            "en-IE",
            "en-IN",
            "en-NZ",
            "en-SG",
            "en-US",
            "en-ZA",
            "es-ES",
            "es-MX",
            "es-US",
            "fi-FI",
            "fr-CA",
            "fr-FR",
            "gu-IN",
            "he-IL",
            "hi-IN",
            "hr-HR",
            "hu-HU",
            "id-ID",
            "it-IT",
            "ja-JP",
            "ka-GE",
            "kn-IN",
            "ko-KR",
            "ml-IN",
            "mr-IN",
            "ms-MY",
            "nl-BE",
            "nl-NL",
            "no-NO",
            "or-IN",
            "pa-IN",
            "pl-PL",
            "pt-BR",
            "pt-PT",
            "ro-RO",
            "ru-RU",
            "sk-SK",
            "sv-SE",
            "ta-IN",
            "te-IN",
            "th-TH",
            "tl-PH",
            "tr-TR",
            "uk-UA",
            "ur-IN",
            "vi-VN",
            "zh-CN",
        ]
    ] = None
    """Language boost for the entry's voice.

    The accepted values depend on the entry's voice (the common set below is the
    superset; the API rejects a value the entry's voice does not accept). Set to
    `auto` for automatic language detection. Dynamic variable templates are only
    supported on the assistant-level `voice_settings.language_boost`, not on an
    entry.

    The plain language names here are the common superset; the regional locales in
    this list are accepted only when the entry's voice is a Telnyx Ultra voice
    (`Telnyx.Ultra.*`), which also accepts them in `<base>-<REGION>` form (`es-MX`,
    `en-GB`, …), canonicalized the same way as the parent
    `voice_settings.language_boost`.
    """

    region: Union[Optional[Literal["global"]], str, None] = None
    """
    ElevenLabs data residency stack that this entry's `api_key_ref` belongs to:
    `global` or a two-letter region code (e.g. `eu`). Requires the entry's own
    `api_key_ref`.
    """

    repetition_penalty: Optional[float] = None
    """
    Repetition penalty for the entry's voice; values must be at least 1.0 and at
    most 2.0.
    """

    similarity_boost: Optional[float] = None
    """Similarity boost for the entry's voice, as in voice_settings.similarity_boost."""

    style: Optional[float] = None
    """Style exaggeration for the entry's voice, as in voice_settings.style."""

    temperature: Optional[float] = None
    """Stability of the entry's voice, as in voice_settings.temperature."""

    top_p: Optional[float] = None
    """
    Top-p sampling for the entry's voice; values must be greater than 0 and at most
    1.0.
    """

    use_speaker_boost: Optional[bool] = None
    """Speaker boost for the entry's voice, as in voice_settings.use_speaker_boost."""

    voice_speed: Optional[float] = None
    """The speed of the voice; unset entries inherit the parent voice_speed.

    Values must be greater than 0 and at most 2.0.
    """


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
    """
    Two-letter ISO 639-1 code of the language the voice synthesizes, for example
    `es`. Applies to Soniox and AssemblyAI voices, which speak every language of
    their model (AssemblyAI voices speak `en`, `es`, `de`, `fr`, `it`, `pt`). When
    unset, the voice synthesizes English.
    """

    language_boost: Union[
        Optional[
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
                "Bengali",
                "Georgian",
                "Gujarati",
                "Kannada",
                "Malayalam",
                "Marathi",
                "Māori",
                "Punjabi",
                "Tagalog",
                "Telugu",
                "bg-BG",
                "bn-IN",
                "cs-CZ",
                "da-DK",
                "de-DE",
                "el-GR",
                "en-AU",
                "en-CA",
                "en-GB",
                "en-IE",
                "en-IN",
                "en-NZ",
                "en-SG",
                "en-US",
                "en-ZA",
                "es-ES",
                "es-MX",
                "es-US",
                "fi-FI",
                "fr-CA",
                "fr-FR",
                "gu-IN",
                "he-IL",
                "hi-IN",
                "hr-HR",
                "hu-HU",
                "id-ID",
                "it-IT",
                "ja-JP",
                "ka-GE",
                "kn-IN",
                "ko-KR",
                "ml-IN",
                "mr-IN",
                "ms-MY",
                "nl-BE",
                "nl-NL",
                "no-NO",
                "or-IN",
                "pa-IN",
                "pl-PL",
                "pt-BR",
                "pt-PT",
                "ro-RO",
                "ru-RU",
                "sk-SK",
                "sv-SE",
                "ta-IN",
                "te-IN",
                "th-TH",
                "tl-PH",
                "tr-TR",
                "uk-UA",
                "ur-IN",
                "vi-VN",
                "zh-CN",
            ]
        ],
        str,
        None,
    ] = None
    """Language hint for speech synthesis.

    Default is null (no hint). Set to `auto` for automatic language detection. Used
    by Telnyx Ultra (`Telnyx.Ultra.*`), Telnyx Qwen3TTS (`Telnyx.Qwen3TTS.*`) and
    MiniMax (`Minimax.*`) voices. The accepted values depend on the voice, and a
    value the voice does not support is rejected with a `400`. Telnyx Ultra accepts
    every listed value except `Afrikaans`, `Catalan`, `Chinese,Yue`, `Filipino`,
    `Nynorsk`, `Persian` and `Slovenian`; `Georgian`, `Kannada`, `Malayalam` and
    `Tagalog` are accepted only for Telnyx Ultra. Telnyx Qwen3TTS accepts `auto`,
    `Chinese`, `English`, `French`, `German`, `Italian`, `Japanese`, `Korean`,
    `Portuguese`, `Russian` and `Spanish`. MiniMax accepts the plain language names
    except `Bengali`, `Georgian`, `Gujarati`, `Kannada`, `Malayalam`, `Marathi`,
    `Māori`, `Punjabi`, `Tagalog` and `Telugu`. For any other voice, the API accepts
    every plain language name except the four that are Telnyx Ultra only; whether
    the hint has an effect depends on the voice provider. The regional locales in
    this list are accepted only by Telnyx Ultra voices; other voices reject them
    with a `400`. Supports dynamic variable templates like `{{caller_language}}`,
    resolved from the assistant's dynamic variables at fetch time.

    Only Telnyx Ultra voices additionally accept regional locales in
    `<base>-<REGION>` form (`es-MX`, `en-GB`, `pt-BR`, …) — the regional locales
    Cartesia's Sonic 3 synthesis supports, used to select an accent where the voice
    offers one. A regional value is matched case-insensitively and with underscores
    normalized (`ES-mx` and `es_mx` both save as `es-MX`); a value that is not a
    supported locale is rejected with a `400`. This list mirrors the accepted
    regional locales; the plain names above stay accepted.
    """

    language_voices: Optional[List[LanguageVoice]] = None
    """
    Per-language voice settings for AI Assistants: when the caller's language is
    detected, the assistant switches to the matching entry for the rest of the call.
    Each entry is a voice settings object plus the two-letter ISO 639-1 `language`
    it applies to; fields the entry leaves unset are inherited from these voice
    settings, and a detected language with no entry keeps these voice settings. Set
    `language_voices` only on the assistant's `voice_settings`, not on a
    conversation-flow node. Voice switching runs only while the transcription
    language is `auto`, `auto_beta`, or `multi`, and only detections at or above the
    runtime confidence gate (default 0.7) switch the voice. Entries cannot use
    OpenAI Live, PersonaPlex, NemotronLabs VoiceChat, or Grok voices, and the same
    restriction applies to the assistant's own voice: setting `language_voices` is
    rejected when the assistant's voice is one of these. An entry's `language` must
    be a language its voice speaks, and for Soniox and AssemblyAI voices it is also
    the synthesis language. At most 10 entries.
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
