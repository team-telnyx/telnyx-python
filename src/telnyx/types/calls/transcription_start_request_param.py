# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, Union, ForwardRef
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr

__all__ = [
    "TranscriptionStartRequestParam",
    "TranscriptionEngineConfig",
    "TranscriptionEngineConfigDeepgramNova2SpecialtyConfig",
    "TranscriptionEngineConfigDeepgramNova3MedicalConfig",
    "TranscriptionEngineConfigDeepgramFluxConfig",
    "TranscriptionEngineConfigDeepgramFluxMultiConfig",
    "TranscriptionEngineConfigTranscriptionEngineCommunityConfig",
]


class TranscriptionEngineConfigDeepgramNova2SpecialtyConfig(TypedDict, total=False):
    """
    Deepgram Nova-2 specialty models: `deepgram/nova-2-medical` (medical vocabulary) and `deepgram/nova-2-phonecall` (low-bandwidth phone audio). English only.
    """

    transcription_engine: Required[Literal["Deepgram"]]

    transcription_model: Required[Literal["deepgram/nova-2-medical", "deepgram/nova-2-phonecall"]]

    hints: SequenceNotStr[str]
    """Nova-2 keyword biasing without intensifiers.

    Up to 100 terms to bias recognition toward. For weighted biasing, use
    `keywords_boosting` instead. Supported on Nova-2 models only (`deepgram/nova-2`,
    `deepgram/nova-2-medical`, `deepgram/nova-2-phonecall`); use `keyterms` on
    Nova-3 and Flux.
    """

    interim_results: bool
    """Whether to send also interim results.

    If set to false, only final results will be sent.
    """

    keywords_boosting: Dict[str, float]
    """
    Keywords and their respective intensifiers (boosting values) to improve
    transcription accuracy for specific words or phrases. The intensifier should be
    a numeric value. Example: `{"snuffleupagus": 5, "systrom": 2, "krieger": 1}`.
    """

    language: "DeepgramEnglishTranscriptionLanguage"
    """Language to transcribe.

    Deepgram's medical and phonecall models support English only.
    """

    smart_format: bool
    """
    Enable Deepgram's smart formatting (capitalization, punctuation, and digit
    normalization). Note: Telnyx defaults this to `true`, overriding Deepgram's
    underlying default of `false` — omit the field to get a smart-formatted
    transcript, or set it to `false` to receive the raw lowercase transcript without
    punctuation.
    """

    utterance_end_ms: int
    """Number of milliseconds of silence to consider an utterance ended.

    Ranges from 0 to 5000 ms.
    """


class TranscriptionEngineConfigDeepgramNova3MedicalConfig(TypedDict, total=False):
    """Deepgram Nova-3 medical model, tuned for medical vocabulary. English only."""

    transcription_engine: Required[Literal["Deepgram"]]

    transcription_model: Required[Literal["deepgram/nova-3-medical"]]

    interim_results: bool
    """Whether to send also interim results.

    If set to false, only final results will be sent.
    """

    keyterms: SequenceNotStr[str]
    """Keyterm prompting.

    Up to 100 domain-specific terms or brand names to bias recognition toward.
    Supported on Nova-3 and Flux models (`deepgram/nova-3`,
    `deepgram/nova-3-medical`, `deepgram/flux`, `deepgram/flux-multi`); use `hints`
    on Nova-2.
    """

    keywords_boosting: Dict[str, float]
    """
    Keywords and their respective intensifiers (boosting values) to improve
    transcription accuracy for specific words or phrases. The intensifier should be
    a numeric value. Example: `{"snuffleupagus": 5, "systrom": 2, "krieger": 1}`.
    """

    language: "DeepgramEnglishTranscriptionLanguage"
    """Language to transcribe.

    Deepgram's medical and phonecall models support English only.
    """

    smart_format: bool
    """
    Enable Deepgram's smart formatting (capitalization, punctuation, and digit
    normalization). Note: Telnyx defaults this to `true`, overriding Deepgram's
    underlying default of `false` — omit the field to get a smart-formatted
    transcript, or set it to `false` to receive the raw lowercase transcript without
    punctuation.
    """

    utterance_end_ms: int
    """Number of milliseconds of silence to consider an utterance ended.

    Ranges from 0 to 5000 ms.
    """


class TranscriptionEngineConfigDeepgramFluxConfig(TypedDict, total=False):
    """
    Deepgram Flux (English), a conversational speech recognition model with built-in end-of-turn detection. `smart_format`, `utterance_end_ms`, `hints` and `keywords_boosting` do not apply to Flux.
    """

    transcription_engine: Required[Literal["Deepgram"]]

    transcription_model: Required[Literal["deepgram/flux"]]

    interim_results: bool
    """Whether to send also interim results.

    If set to false, only final results will be sent.
    """

    keyterms: SequenceNotStr[str]
    """Keyterm prompting.

    Up to 100 domain-specific terms or brand names to bias recognition toward.
    Supported on Nova-3 and Flux models (`deepgram/nova-3`,
    `deepgram/nova-3-medical`, `deepgram/flux`, `deepgram/flux-multi`); use `hints`
    on Nova-2.
    """

    language: Literal["en"]
    """Language to transcribe. `deepgram/flux` supports English only."""


class TranscriptionEngineConfigDeepgramFluxMultiConfig(TypedDict, total=False):
    """
    Deepgram Flux multilingual, a conversational speech recognition model with built-in end-of-turn detection. `smart_format`, `utterance_end_ms`, `hints` and `keywords_boosting` do not apply to Flux.
    """

    transcription_engine: Required[Literal["Deepgram"]]

    transcription_model: Required[Literal["deepgram/flux-multi"]]

    interim_results: bool
    """Whether to send also interim results.

    If set to false, only final results will be sent.
    """

    keyterms: SequenceNotStr[str]
    """Keyterm prompting.

    Up to 100 domain-specific terms or brand names to bias recognition toward.
    Supported on Nova-3 and Flux models (`deepgram/nova-3`,
    `deepgram/nova-3-medical`, `deepgram/flux`, `deepgram/flux-multi`); use `hints`
    on Nova-2.
    """

    language: Literal["en", "es", "fr", "de", "hi", "ru", "pt", "ja", "it", "nl", "auto"]
    """Language to transcribe.

    Flux-multi uses the language as a hint; `auto` lets Flux detect the language.
    """


class TranscriptionEngineConfigTranscriptionEngineCommunityConfig(TypedDict, total=False):
    """
    Settings for a community STT engine, used with the engine's name in `transcription_engine` (any name that is not a built-in engine). See [Community STT engines](/docs/voice/stt/community-engines).
    """

    api_key_ref: Required[str]
    """
    The identifier of the
    [integration secret](/api-reference/integration-secrets/create-a-secret) in your
    organization that holds the key the engine expects. The engine is called with
    your own key: Telnyx holds none for it.
    """

    interim_results: bool
    """
    Whether to send interim (non-final) transcription results in addition to final
    ones.
    """

    language: str
    """The language of the audio to be transcribed.

    Unlike the built-in engines, this isn't checked against a fixed list: it is
    passed through to the registered engine, which accepts the languages its
    selected model lists. `auto` resolves to that model's language when it lists
    only one.
    """

    transcription_model: str
    """One of the community engine's own models, as listed in its `models`.

    Without it, the engine's default model is used.
    """


if TYPE_CHECKING:
    TranscriptionEngineConfig: TypeAlias = Union[
        "TranscriptionEngineGoogleConfigParam",
        "TranscriptionEngineTelnyxConfigParam",
        "DeepgramNova2ConfigParam",
        TranscriptionEngineConfigDeepgramNova2SpecialtyConfig,
        "DeepgramNova3ConfigParam",
        TranscriptionEngineConfigDeepgramNova3MedicalConfig,
        TranscriptionEngineConfigDeepgramFluxConfig,
        TranscriptionEngineConfigDeepgramFluxMultiConfig,
        "TranscriptionEngineAzureConfigParam",
        "TranscriptionEngineXaiConfigParam",
        "TranscriptionEngineAssemblyaiConfigParam",
        "TranscriptionEngineSpeechmaticsConfigParam",
        "TranscriptionEngineSonioxConfigParam",
        "TranscriptionEngineParakeetConfigParam",
        "TranscriptionEngineHumainConfigParam",
        "TranscriptionEngineReson8ConfigParam",
        "TranscriptionEngineCohereConfigParam",
        "TranscriptionEngineAConfigParam",
        "TranscriptionEngineBConfigParam",
        TranscriptionEngineConfigTranscriptionEngineCommunityConfig,
    ]
else:
    TranscriptionEngineConfig = Union[
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineGoogleConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineTelnyxConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramNova2ConfigParam"),
        TranscriptionEngineConfigDeepgramNova2SpecialtyConfig,
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).DeepgramNova3ConfigParam"),
        TranscriptionEngineConfigDeepgramNova3MedicalConfig,
        TranscriptionEngineConfigDeepgramFluxConfig,
        TranscriptionEngineConfigDeepgramFluxMultiConfig,
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineAzureConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineXaiConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineAssemblyaiConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineSpeechmaticsConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineSonioxConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineParakeetConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineHumainConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineReson8ConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineCohereConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineAConfigParam"),
        ForwardRef(f"__import__({__name__!r}, fromlist=('',)).TranscriptionEngineBConfigParam"),
        TranscriptionEngineConfigTranscriptionEngineCommunityConfig,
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


from .deepgram_nova2_config_param import DeepgramNova2ConfigParam
from .deepgram_nova3_config_param import DeepgramNova3ConfigParam
from .transcription_engine_a_config_param import TranscriptionEngineAConfigParam
from .transcription_engine_b_config_param import TranscriptionEngineBConfigParam
from .transcription_engine_xai_config_param import TranscriptionEngineXaiConfigParam
from .deepgram_english_transcription_language import DeepgramEnglishTranscriptionLanguage
from .transcription_engine_azure_config_param import TranscriptionEngineAzureConfigParam
from .transcription_engine_cohere_config_param import TranscriptionEngineCohereConfigParam
from .transcription_engine_google_config_param import TranscriptionEngineGoogleConfigParam
from .transcription_engine_humain_config_param import TranscriptionEngineHumainConfigParam
from .transcription_engine_reson8_config_param import TranscriptionEngineReson8ConfigParam
from .transcription_engine_soniox_config_param import TranscriptionEngineSonioxConfigParam
from .transcription_engine_telnyx_config_param import TranscriptionEngineTelnyxConfigParam
from .transcription_engine_parakeet_config_param import TranscriptionEngineParakeetConfigParam
from .transcription_engine_assemblyai_config_param import TranscriptionEngineAssemblyaiConfigParam
from .transcription_engine_speechmatics_config_param import TranscriptionEngineSpeechmaticsConfigParam
