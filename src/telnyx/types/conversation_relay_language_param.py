# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypedDict

from .calls.aws_voice_settings_param import AwsVoiceSettingsParam
from .shared_params.xai_voice_settings import XaiVoiceSettings
from .calls.soniox_voice_settings_param import SonioxVoiceSettingsParam
from .calls.telnyx_voice_settings_param import TelnyxVoiceSettingsParam
from .shared_params.azure_voice_settings import AzureVoiceSettings
from .shared_params.inworld_voice_settings import InworldVoiceSettings
from .shared_params.minimax_voice_settings import MinimaxVoiceSettings
from .shared_params.resemble_voice_settings import ResembleVoiceSettings
from .calls.eleven_labs_voice_settings_param import ElevenLabsVoiceSettingsParam

__all__ = [
    "ConversationRelayLanguageParam",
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


class ConversationRelayLanguageParam(TypedDict, total=False):
    language: Required[str]
    """BCP 47 language tag for this language configuration."""

    speech_model: str
    """Conversation Relay speech model.

    Prefer `transcription_engine_config.transcription_model` when configuring
    speech-to-text.
    """

    transcription_engine: Union[
        Literal["Google", "Telnyx", "Deepgram", "Azure", "xAI", "AssemblyAI", "Speechmatics", "Soniox", "A", "B"], str
    ]
    """Engine to use for speech recognition.

    Legacy values `A` - `Google`, `B` - `Telnyx` are supported for backward
    compatibility. When provided in a Conversation Relay language entry, Telnyx
    derives `transcription_provider` and `speech_model` for that language. Any other
    name is the unique name of a community-registered STT engine: its key goes in
    `transcription_engine_config.api_key_ref` and its model, if any, in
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

    transcription_provider: str
    """Conversation Relay transcription provider name.

    Prefer `transcription_engine` when configuring speech-to-text.
    """

    tts_provider: str
    """Text-to-speech provider for this language.

    If omitted and `voice` is provided, Telnyx derives the provider from the voice
    identifier.
    """

    voice: str
    """Voice identifier for this language."""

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

    `background_audio` replaces the session's background audio while this language
    is active; a language without one uses the top-level
    `voice_settings.background_audio`.
    """


from .calls.conversation_relay_background_audio_param import ConversationRelayBackgroundAudioParam
from .calls.conversation_relay_transcription_engine_config_param import ConversationRelayTranscriptionEngineConfigParam
