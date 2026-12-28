# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union, ForwardRef
from typing_extensions import Literal, TypeAlias, TypedDict

__all__ = [
    "TranscriptionStartRequestParam",
    "TranscriptionEngineConfig",
    "TranscriptionEngineConfigTranscriptionEngineHumainConfig",
]


class TranscriptionEngineConfigTranscriptionEngineHumainConfig(TypedDict, total=False):
    language: Literal["ar", "en", "codeswitch", "auto"]
    """The language of the audio to be transcribed.

    `codeswitch` enables Arabic/English code-switching. `auto` resolves server-side
    to code-switching.
    """

    transcription_engine: Literal["Humain"]
    """Engine identifier for Humain transcription service"""

    transcription_model: Literal["humain/realtime"]
    """The model to use for transcription."""


if TYPE_CHECKING:
    TranscriptionEngineConfig: TypeAlias = Union[
        "TranscriptionEngineGoogleConfigParam",
        "TranscriptionEngineTelnyxConfigParam",
        "DeepgramNova2ConfigParam",
        "DeepgramNova2SpecialtyConfigParam",
        "DeepgramNova3ConfigParam",
        "DeepgramNova3MedicalConfigParam",
        "DeepgramFluxConfigParam",
        "DeepgramFluxMultiConfigParam",
        "TranscriptionEngineAzureConfigParam",
        "TranscriptionEngineXaiConfigParam",
        "TranscriptionEngineAssemblyaiConfigParam",
        "TranscriptionEngineSpeechmaticsConfigParam",
        "TranscriptionEngineSonioxConfigParam",
        "TranscriptionEngineParakeetConfigParam",
        TranscriptionEngineConfigTranscriptionEngineHumainConfig,
        "TranscriptionEngineReson8ConfigParam",
        "TranscriptionEngineFishAudioConfigParam",
        "TranscriptionEngineCohereConfigParam",
        "TranscriptionEngineAConfigParam",
        "TranscriptionEngineBConfigParam",
        "TranscriptionEngineCommunityConfigParam",
    ]
else:
    TranscriptionEngineConfig = Union[
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineGoogleConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineTelnyxConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramNova2ConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramNova2SpecialtyConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramNova3ConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramNova3MedicalConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramFluxConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramFluxMultiConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineAzureConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineXaiConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineAssemblyaiConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineSpeechmaticsConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineSonioxConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineParakeetConfigParam"),
        TranscriptionEngineConfigTranscriptionEngineHumainConfig,
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineReson8ConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineFishAudioConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineCohereConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineAConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineBConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineCommunityConfigParam"),
    ]


class TranscriptionStartRequestParam(TypedDict, total=False):
    client_state: str
    """Use this field to add state to every subsequent webhook.

    It must be a valid Base-64 encoded string.
    """

    command_id: str
    """Use this field to avoid duplicate commands.

    Telnyx will ignore any command with the same `command_id` for the same
    `call_control_id`.
    """

    transcription_engine: Union[
        Literal[
            "Google",
            "Telnyx",
            "Deepgram",
            "Azure",
            "xAI",
            "AssemblyAI",
            "Speechmatics",
            "Soniox",
            "Parakeet",
            "Humain",
            "Reson8",
            "Cohere",
            "FishAudio",
            "A",
            "B",
        ],
        str,
    ]
    """Engine to use for speech recognition.

    Legacy values `A` - `Google`, `B` - `Telnyx` are supported for backward
    compatibility. Any other name is the unique name of a community-registered STT
    engine, called with the key in `transcription_engine_config.api_key_ref` — see
    [Community STT engines](/docs/voice/stt/community-engines).
    """

    transcription_engine_config: TranscriptionEngineConfig
    """Engine-specific settings.

    For a built-in engine, the object matching `transcription_engine`. For a
    community engine, its settings: the required `api_key_ref`, and an optional
    `transcription_model`, `language` and `interim_results`.
    """

    transcription_tracks: str
    """Indicates which leg of the call will be transcribed.

    Use `inbound` for the leg that requested the transcription, `outbound` for the
    other leg, and `both` for both legs of the call. Will default to `inbound`.
    """


from .deepgram_flux_config_param import DeepgramFluxConfigParam
from .deepgram_nova2_config_param import DeepgramNova2ConfigParam
from .deepgram_nova3_config_param import DeepgramNova3ConfigParam
from .deepgram_flux_multi_config_param import DeepgramFluxMultiConfigParam
from .deepgram_nova3_medical_config_param import DeepgramNova3MedicalConfigParam
from .transcription_engine_a_config_param import TranscriptionEngineAConfigParam
from .transcription_engine_b_config_param import TranscriptionEngineBConfigParam
from .deepgram_nova2_specialty_config_param import DeepgramNova2SpecialtyConfigParam
from .transcription_engine_xai_config_param import TranscriptionEngineXaiConfigParam
from .transcription_engine_azure_config_param import TranscriptionEngineAzureConfigParam
from .transcription_engine_cohere_config_param import TranscriptionEngineCohereConfigParam
from .transcription_engine_google_config_param import TranscriptionEngineGoogleConfigParam
from .transcription_engine_reson8_config_param import TranscriptionEngineReson8ConfigParam
from .transcription_engine_soniox_config_param import TranscriptionEngineSonioxConfigParam
from .transcription_engine_telnyx_config_param import TranscriptionEngineTelnyxConfigParam
from .transcription_engine_parakeet_config_param import TranscriptionEngineParakeetConfigParam
from .transcription_engine_community_config_param import TranscriptionEngineCommunityConfigParam
from .transcription_engine_assemblyai_config_param import TranscriptionEngineAssemblyaiConfigParam
from .transcription_engine_fish_audio_config_param import TranscriptionEngineFishAudioConfigParam
from .transcription_engine_speechmatics_config_param import TranscriptionEngineSpeechmaticsConfigParam
