# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypedDict

__all__ = ["TranscriptionConfigParam"]


class TranscriptionConfigParam(TypedDict, total=False):
    """The settings associated with speech to text for the voice assistant.

    This is only relevant if the assistant uses a text-to-text language model. Any assistant using a model with native audio support (e.g. `fixie-ai/ultravox-v0_4`) will ignore this field.
    """

    api_key_ref: str
    """
    Integration secret identifier for the key the transcription provider is called
    with. Required with a community STT engine, whose key belongs to that engine.
    Also used for Azure transcription regions that require a customer-provided key.
    """

    language: str
    """The language of the audio to be transcribed.

    If not set, or if set to `auto`, supported models will automatically detect the
    language. Supported and meaningful values depend on the selected transcription
    `model`. For `deepgram/flux`, supported values are: `auto` (Telnyx language
    detection controls the language hint), `multi` (no language hint), and
    language-specific hints `en`, `es`, `fr`, `de`, `hi`, `ru`, `pt`, `ja`, `it`,
    and `nl`. For `soniox/stt-rt-v4` and `soniox/stt-rt-v6`, `auto` omits the
    language hint and lets Soniox auto-detect; ISO 639-1 codes (e.g. `en`, `es`)
    bias detection toward that language. For `assemblyai/stt-3-7-realtime-agent`
    (and its legacy aliases `assemblyai/universal-3-6-pro`,
    `assemblyai/universal-3-5-pro`, and `assemblyai/universal-streaming`), `auto`
    (or unset) enables native multilingual code-switching; language codes (`en`,
    `es`, `de`, `fr`, `pt`, `it`, `tr`, `nl`, `sv`, `no`, `da`, `fi`, `hi`, `vi`,
    `ar`, `he`, `ja`, `zh`, `ur`, `ru`, `ko`, `ca`, `gl`, `ro`, `et`, `fa`, `yue`,
    `af`, `mr`, `zu`, `xh`, `nn`) bias the session to that language. For
    `humain/realtime`, supported values are `ar`, `en`, `codeswitch` (Arabic/English
    code-switching), and `auto` (resolves server-side to code-switching). Unlike
    other models, `humain/realtime` does not fall back to `auto` when `language` is
    omitted — omitting it applies `en` instead. For `reson8/turns`, supported values
    are `auto` (or unset) for automatic language detection, and the language codes
    `nl`, `en`, `fr`, `fy`, `de`, `it`, `pl`, `pt`, `es`, and `sv` to fix the
    transcription language. For `cohere/ar-stt`, supported values are `ar` and `en`;
    unlike other models, this model does not auto-detect and defaults to `ar` when
    `language` is omitted. For `speechmatics/linden-1`, there is no auto-detect; set
    a code from Speechmatics' Realtime language list (see
    `SpeechmaticsTranscriptionLanguage`); unset defaults to `en`, while an explicit
    `auto`, `auto_beta`, or `multi` is rejected (unlike `speechmatics/standard`,
    which defaults to `en`). For `fish/transcribe-stream-2`, supported values are
    `auto` (or unset) and `ar`, `cs`, `da`, `de`, `el`, `en`, `es`, `fa`, `fi`,
    `fr`, `hi`, `hu`, `id`, `it`, `ja`, `ko`, `mk`, `ms`, `nl`, `pl`, `pt`, `ro`,
    `ru`, `sv`, `th`, `tl`, `tr`, `vi`, `zh`; Fish Audio detects the language of
    each turn, so a code is validated but does not change recognition.
    """

    model: Union[
        Literal[
            "deepgram/flux",
            "flux",
            "deepgram/nova-3",
            "deepgram/nova-2",
            "speechmatics/standard",
            "speechmatics/enhanced",
            "speechmatics/linden-1",
            "assemblyai/stt-3-7-realtime-agent",
            "assemblyai/universal-3-6-pro",
            "assemblyai/universal-3-5-pro",
            "assemblyai/universal-streaming",
            "xai/grok-stt",
            "soniox/stt-rt-v4",
            "soniox/stt-rt-v6",
            "nvidia/parakeet-v3",
            "omi-health/omi-med-stt-v1",
            "humain/realtime",
            "reson8/turns",
            "fish/transcribe-stream-2",
            "cohere/ar-stt",
            "azure/fast",
            "azure/realtime",
            "google/latest_long",
            "distil-whisper/distil-large-v2",
            "openai/whisper-large-v3-turbo",
        ],
        str,
    ]
    """The speech to text model to be used by the voice assistant.

    Supported models include:

    - `deepgram/flux` (or `flux`) for live streaming turn-taking.
    - `deepgram/nova-3` and `deepgram/nova-2` for live streaming transcription.
    - `speechmatics/standard` and `speechmatics/enhanced` for live streaming
      transcription.
    - `speechmatics/linden-1` (preview, vendor-hosted) for live streaming
      transcription; no auto-detect, so set `language` from Speechmatics' Realtime
      language list (defaults to `en`).
    - `assemblyai/stt-3-7-realtime-agent` (AssemblyAI STT-3.7 Realtime Agent) for
      live streaming transcription. The legacy aliases
      `assemblyai/universal-3-6-pro`, `assemblyai/universal-3-5-pro`, and
      `assemblyai/universal-streaming` are still accepted and run the same STT-3.7
      Realtime Agent model.
    - `xai/grok-stt` for live streaming transcription.
    - `soniox/stt-rt-v4` and `soniox/stt-rt-v6` for live streaming multilingual
      transcription with automatic language detection.
    - `nvidia/parakeet-v3` for multilingual transcription with automatic language
      detection.
    - `omi-health/omi-med-stt-v1` for English-only medical transcription
      (Parakeet-based).
    - `humain/realtime` for live streaming transcription with native Arabic and
      Arabic/English code-switching support.
    - `reson8/turns` for live streaming turn-based transcription of 10 European
      languages with automatic language detection.
    - `fish/transcribe-stream-2` for live streaming turn-based transcription with
      automatic language detection across 29 languages.
    - `cohere/ar-stt` for non-streaming Arabic and English transcription.
    - `azure/fast` and `azure/realtime`; Azure models require `region`, and
      unsupported regions require `api_key_ref`.
    - `google/latest_long` for non-streaming multilingual transcription.
    - `distil-whisper/distil-large-v2` for lower-latency English-only non-streaming
      transcription.
    - `openai/whisper-large-v3-turbo` for multilingual non-streaming transcription
      with automatic language detection.
    - Any other `model` is the name of a community STT engine published by another
      organization or registered by you (its default model is used), or
      `<engine>/<model>` for one of that engine's own models, called with your own
      key (`api_key_ref`, required). See
      [Community STT engines](/docs/voice/stt/community-engines).
    """
