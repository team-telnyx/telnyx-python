# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr
from .aws_voice_settings_param import AwsVoiceSettingsParam
from .soniox_voice_settings_param import SonioxVoiceSettingsParam
from .telnyx_voice_settings_param import TelnyxVoiceSettingsParam
from .eleven_labs_voice_settings_param import ElevenLabsVoiceSettingsParam
from ..shared_params.xai_voice_settings import XaiVoiceSettings
from ..conversation_relay_language_param import ConversationRelayLanguageParam
from ..shared_params.azure_voice_settings import AzureVoiceSettings
from ..shared_params.inworld_voice_settings import InworldVoiceSettings
from ..shared_params.minimax_voice_settings import MinimaxVoiceSettings
from ..shared_params.resemble_voice_settings import ResembleVoiceSettings
from ..conversation_relay_interruption_settings_param import ConversationRelayInterruptionSettingsParam

__all__ = [
    "ActionStartConversationRelayParams",
    "Assistant",
    "ConversationRelaySettings",
    "VoiceSettingsElevenLabsVoiceSettings",
    "VoiceSettingsTelnyxVoiceSettings",
    "VoiceSettingsAwsVoiceSettings",
    "VoiceSettingsMinimaxVoiceSettings",
    "VoiceSettingsAzureVoiceSettings",
    "VoiceSettingsResembleVoiceSettings",
    "VoiceSettingsInworldVoiceSettings",
    "VoiceSettingsXAIVoiceSettings",
    "VoiceSettingsSonioxVoiceSettings",
]


class ActionStartConversationRelayParams(TypedDict, total=False):
    assistant: Assistant
    """Custom parameters for the Conversation Relay session.

    Pass key-value data as `assistant.dynamic_variables` to make it available to the
    relay session.
    """

    client_state: str
    """Use this field to add state to subsequent webhooks.

    It must be a valid Base-64 encoded string.
    """

    command_id: str
    """Use this field to avoid duplicate commands.

    Telnyx will ignore any command with the same `command_id` for the same
    `call_control_id`.
    """

    conversation_relay_dtmf_detection: bool
    """Enable DTMF detection for the relay session."""

    conversation_relay_settings: ConversationRelaySettings
    """Conversation Relay connection settings.

    This object can provide `url`, `dtmf_detection`, `interruptible`,
    `interruptible_greeting`, and `languages`. Top-level aliases override nested
    values when both are present.
    """

    conversation_relay_url: str
    """WebSocket URL for your Conversation Relay server.

    Must start with `ws://` or `wss://`.
    """

    custom_parameters: Dict[str, object]
    """
    Custom key-value parameters forwarded to the relay session as
    `assistant.dynamic_variables`. If `assistant.dynamic_variables` is also present,
    these values are merged in.
    """

    dtmf_detection: bool
    """Public alias for `conversation_relay_dtmf_detection`.

    If both are present, this value wins.
    """

    events: SequenceNotStr[str]
    """An opt-in array of outbound WebSocket message streams to subscribe to.

    Recognized values are `speaker-events` (sends `agentSpeaking` and
    `clientSpeaking` messages) and `tokens-played` (sends `tokensPlayed` messages
    carrying the text just played over text-to-speech). When omitted, none of these
    messages are sent. Unrecognized values are accepted and ignored. (The TeXML
    `<ConversationRelay events="...">` attribute accepts the equivalent
    space-separated string, which is normalized to this array.)
    """

    greeting: str
    """Text played when the relay session starts."""

    interruptible: "ConversationRelayInterruptible"
    """Controls when caller input can interrupt assistant speech.

    `any` allows speech or DTMF interruptions; `none` disables interruptions;
    `speech` allows speech only; `dtmf` allows DTMF only.
    """

    interruptible_greeting: "ConversationRelayInterruptible"
    """Controls when caller input can interrupt assistant speech.

    `any` allows speech or DTMF interruptions; `none` disables interruptions;
    `speech` allows speech only; `dtmf` allows DTMF only.
    """

    interruption_settings: ConversationRelayInterruptionSettingsParam
    """Settings for handling caller interruptions during Conversation Relay speech."""

    language: str
    """Default language for the relay session.

    This value is used for both text-to-speech and speech recognition.
    """

    languages: Iterable[ConversationRelayLanguageParam]
    """Per-language TTS and transcription settings."""

    provider: str
    """Structured voice provider.

    Must be supplied together with `structured_provider`.
    """

    structured_provider: Dict[str, object]
    """Provider-specific structured voice settings.

    Must be supplied together with `provider`; Telnyx sends the value as the nested
    provider configuration for Conversation Relay.
    """

    transcription: Dict[str, object]
    """Not supported for Conversation Relay start requests.

    Use `transcription_engine` and `transcription_engine_config` instead.
    """

    transcription_engine: Union[
        Literal["Google", "Telnyx", "Deepgram", "Azure", "xAI", "AssemblyAI", "Speechmatics", "Soniox", "A", "B"], str
    ]
    """Engine to use for speech recognition.

    Legacy values `A` - `Google`, `B` - `Telnyx` are supported for backward
    compatibility. For Conversation Relay, use this field with
    `transcription_engine_config`; the `transcription` object is not supported. Any
    other name is the unique name of a community-registered STT engine: its key goes
    in `transcription_engine_config.api_key_ref` and its model, if any, in
    `transcription_engine_config.transcription_model` — see
    [Community STT engines](/docs/voice/stt/community-engines).
    """

    transcription_engine_config: "ConversationRelayTranscriptionEngineConfigParam"
    """Engine-specific transcription settings for Conversation Relay.

    This accepts the same provider-specific options used by the Call Transcription
    Start command, such as `transcription_model`, without requiring the engine
    discriminator to be repeated inside this object. With Deepgram Flux
    (`deepgram/flux`), `interim_results`, `eot_threshold` and `eager_eot_threshold`
    control the interim prompts and the `eagerEndOfTurn` and `turnResumed` frames
    sent to your WebSocket server.
    """

    tts_provider: str
    """Text-to-speech provider.

    If omitted, Telnyx derives it from `voice` or `provider`.
    """

    url: str
    """Public alias for `conversation_relay_url`.

    Must start with `ws://` or `wss://`. If both are present, this value wins.
    """

    voice: str
    """The voice to be used by the voice assistant.

    Currently we support ElevenLabs, Telnyx and AWS voices.

    **Supported Providers:**

    - **AWS:** Use `AWS.Polly.<VoiceId>` (e.g., `AWS.Polly.Joanna`). For neural
      voices, which provide more realistic, human-like speech, append `-Neural` to
      the `VoiceId` (e.g., `AWS.Polly.Joanna-Neural`). Check the
      [available voices](https://docs.aws.amazon.com/polly/latest/dg/available-voices.html)
      for compatibility.
    - **Azure:** Use `Azure.<VoiceId>` (e.g., `Azure.en-CA-ClaraNeural`,
      `Azure.en-CA-LiamNeural`, `Azure.en-US-BrianMultilingualNeural`,
      `Azure.en-US-Ava:DragonHDLatestNeural`). For a complete list of voices, go to
      [Azure Voice Gallery](https://speech.microsoft.com/portal/voicegallery).
    - **ElevenLabs:** Use `ElevenLabs.<ModelId>.<VoiceId>` (e.g.,
      `ElevenLabs.BaseModel.John`). The `ModelId` part is optional. To use
      ElevenLabs, you must provide your ElevenLabs API key as an integration secret
      under `"voice_settings": {"api_key_ref": "<secret_id>"}`. See
      [integration secrets documentation](https://developers.telnyx.com/api/secrets-manager/integration-secrets/create-integration-secret)
      for details. Check
      [available voices](https://elevenlabs.io/docs/api-reference/get-voices).
    - **Telnyx:** Use `Telnyx.<model_id>.<voice_id>`
    - **Inworld:** Use `Inworld.<ModelId>.<VoiceId>` (e.g., `Inworld.Mini.Loretta`,
      `Inworld.Max.Oliver`, `Inworld.TTS2.Loretta`). Supported models: `Mini`,
      `Max`, `TTS2`.
    - **Fish Audio:** Use `FishAudio.<ModelId>.<VoiceId>` (e.g.,
      `FishAudio.s2.1-pro.<reference_id>`). Supported models: `s3-pro`, `s2.1-pro`,
      `s2-pro`, `drama-3`. `VoiceId` is a Fish Voice-Library reference ID.
    - **Soniox:** Use `Soniox.<ModelId>.<VoiceId>` (e.g., `Soniox.tts-rt-v2.Emma`).
      Supported model: `tts-rt-v2`. Browse the catalog via the
      [Voices API](https://developers.telnyx.com/api-reference/text-to-speech-commands/list-available-voices).
      Every voice speaks all supported languages; set `language` to the two-letter
      ISO 639-1 code of the text, for example `it`. SSML is not supported. Use
      `voice_settings` to configure `speed` (0.7 to 1.3) and `reduce_silence`.
    - **xAI:** Use `xAI.<VoiceId>` (e.g., `xAI.eve`). Available voices: `eve`,
      `ara`, `rex`, `sal`, `leo`.
    - **Humain:** Use `Humain.<VoiceId>` (e.g., `Humain.sara-ar`). Available voices:
      `sara-en`, `abdulaziz-en`, `sara-ar`, `abdulaziz-ar`, `nourah-ar`,
      `abdullah-ar`. Native Arabic (Saudi dialect) and English voices only — no
      `ModelId` segment.
    """

    voice_settings: Union[
        VoiceSettingsElevenLabsVoiceSettings,
        VoiceSettingsTelnyxVoiceSettings,
        VoiceSettingsAwsVoiceSettings,
        VoiceSettingsMinimaxVoiceSettings,
        VoiceSettingsAzureVoiceSettings,
        VoiceSettingsResembleVoiceSettings,
        VoiceSettingsInworldVoiceSettings,
        VoiceSettingsXAIVoiceSettings,
        VoiceSettingsSonioxVoiceSettings,
    ]
    """The settings associated with the voice selected.

    `background_audio` sets audio that loops under the relay session for its whole
    duration.
    """


class Assistant(TypedDict, total=False, extra_items=object):  # type: ignore[call-arg]
    """Custom parameters for the Conversation Relay session.

    Pass key-value data as `assistant.dynamic_variables` to make it available to the relay session.
    """

    dynamic_variables: Dict[str, str]
    """Custom key-value parameters forwarded to the Conversation Relay session."""


class ConversationRelaySettings(TypedDict, total=False):
    """Conversation Relay connection settings.

    This object can provide `url`, `dtmf_detection`, `interruptible`, `interruptible_greeting`, and `languages`. Top-level aliases override nested values when both are present.
    """

    url: Required[str]
    """WebSocket URL for your Conversation Relay server.

    Must start with `ws://` or `wss://`.
    """

    dtmf_detection: bool
    """Whether to enable DTMF detection during the relay session."""

    events: SequenceNotStr[str]
    """An opt-in array of outbound WebSocket message streams to subscribe to.

    Recognized values are `speaker-events` (sends `agentSpeaking` and
    `clientSpeaking` messages) and `tokens-played` (sends `tokensPlayed` messages
    carrying the text just played over text-to-speech). When omitted, none of these
    messages are sent. Unrecognized values are accepted and ignored. (The TeXML
    `<ConversationRelay events="...">` attribute accepts the equivalent
    space-separated string, which is normalized to this array.)
    """

    interruptible: "ConversationRelayInterruptible"
    """Controls when caller input can interrupt assistant speech.

    `any` allows speech or DTMF interruptions; `none` disables interruptions;
    `speech` allows speech only; `dtmf` allows DTMF only.
    """

    interruptible_greeting: "ConversationRelayInterruptible"
    """Controls when caller input can interrupt assistant speech.

    `any` allows speech or DTMF interruptions; `none` disables interruptions;
    `speech` allows speech only; `dtmf` allows DTMF only.
    """

    languages: Iterable[ConversationRelayLanguageParam]
    """Language-specific TTS and transcription settings."""


class VoiceSettingsElevenLabsVoiceSettings(ElevenLabsVoiceSettingsParam, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsTelnyxVoiceSettings(TelnyxVoiceSettingsParam, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsAwsVoiceSettings(AwsVoiceSettingsParam, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsMinimaxVoiceSettings(MinimaxVoiceSettings, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsAzureVoiceSettings(AzureVoiceSettings, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsResembleVoiceSettings(ResembleVoiceSettings, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsInworldVoiceSettings(InworldVoiceSettings, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsXAIVoiceSettings(XaiVoiceSettings, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


class VoiceSettingsSonioxVoiceSettings(SonioxVoiceSettingsParam, total=False):
    background_audio: "ConversationRelayBackgroundAudioParam"
    """Background audio that Conversation Relay loops under the relay session.

    It starts with the session and stops when the session ends, so no
    `playback_stop` command is needed. `volume` applies to `predefined_media` only.
    An unrecognized `type` or `predefined_media` name, or a `media_url` value that
    isn't an absolute URL, plays silence without returning an error. This is the
    same setting as the TeXML `<ConversationRelay>` `backgroundAudioType` and
    `backgroundAudioValue` attributes; see
    [Background audio](/docs/voice/programmable-voice/texml-verbs/conversationrelay#background-audio).
    """


from .conversation_relay_interruptible import ConversationRelayInterruptible
from .conversation_relay_background_audio_param import ConversationRelayBackgroundAudioParam
from .conversation_relay_transcription_engine_config_param import ConversationRelayTranscriptionEngineConfigParam
