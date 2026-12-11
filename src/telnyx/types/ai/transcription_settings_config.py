# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ..._models import BaseModel

__all__ = ["TranscriptionSettingsConfig"]


class TranscriptionSettingsConfig(BaseModel):
    context: Optional[str] = None
    """Available only for soniox/stt-rt-v4, soniox/stt-rt-v5, and soniox/stt-rt-v6.

    A comma-separated list of terms to boost for recognition during transcription,
    for staff names, building names, or other domain-specific vocabulary. This field
    may be templated with
    [dynamic variables](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables)
    using mustache syntax (e.g. `Telnyx,{{customer_name}},VoIP`). Variables are
    resolved at call time before the value is sent to Soniox.
    """

    eager_eot_threshold: Optional[float] = None
    """Available only for deepgram/flux.

    Confidence threshold for eager end of turn detection. Must be lower than or
    equal to eot_threshold. Setting this equal to eot_threshold effectively disables
    eager end of turn.
    """

    enable_endpoint_detection: Optional[bool] = None
    """Available only for soniox/stt-rt-v4, soniox/stt-rt-v5, and soniox/stt-rt-v6.

    When true, Soniox emits end-of-utterance events at the cadence configured by
    `max_endpoint_delay_ms`.
    """

    end_of_turn_confidence_threshold: Optional[float] = None
    """Deprecated and ignored.

    Accepted for backwards compatibility. AssemblyAI turn detection is configured
    with min_turn_silence and max_turn_silence.
    """

    eot_threshold: Optional[float] = None
    """Available only for deepgram/flux.

    Confidence required to trigger an end of turn. Higher values = more reliable
    turn detection but slightly increased latency.
    """

    eot_timeout_ms: Optional[int] = None
    """Available only for deepgram/flux.

    Maximum milliseconds of silence before forcing an end of turn, regardless of
    confidence. Telnyx passes this value to Deepgram Flux, which applies it only
    after it has detected the start of a turn: it caps the silence that follows
    speech inside that turn. It does not bound silence when no turn was detected,
    for example when the caller has not spoken.
    """

    interim_results: Optional[bool] = None
    """Available only for soniox/stt-rt-v4, soniox/stt-rt-v5, and soniox/stt-rt-v6.

    When true, Soniox streams interim (non-final) results in addition to finalized
    transcripts.
    """

    keyterm: Optional[str] = None
    """
    A comma-separated list of key terms to boost for recognition during
    transcription, used by Deepgram, Reson8, Speechmatics Linden 1, AssemblyAI and
    Fish Audio fish/transcribe-stream-2 models. Helps improve accuracy for
    domain-specific terminology, proper nouns, or uncommon words. At most 1000
    characters in total. For assemblyai/stt-3-7-realtime-agent (and its legacy
    aliases assemblyai/universal-3-6-pro, assemblyai/universal-3-5-pro, and
    assemblyai/universal-streaming), also at most 100 terms of up to 50 characters
    each. For fish/transcribe-stream-2, the first 100 distinct terms are used, each
    shortened to 32 characters. This field may be templated with
    [dynamic variables](https://developers.telnyx.com/docs/inference/ai-assistants/dynamic-variables)
    using mustache syntax (e.g. `Telnyx,{{customer_name}},VoIP`). Variables are
    resolved at call time before the value is sent to the speech-to-text engine.
    """

    language_hints: Optional[List[str]] = None
    """Available only for soniox/stt-rt-v4, soniox/stt-rt-v5, and soniox/stt-rt-v6.

    A list of ISO 639-1 language codes (e.g. `["nl", "fr"]`) to pin recognition to
    multiple languages at once, overriding the single hint derived from `language`.
    """

    max_endpoint_delay_ms: Optional[int] = None
    """Available only for soniox/stt-rt-v4, soniox/stt-rt-v5, and soniox/stt-rt-v6.

    Maximum silence (in milliseconds) before Soniox emits an end-of-utterance event.
    Only honored when `enable_endpoint_detection` is true.
    """

    max_turn_silence: Optional[int] = None
    """
    Available only for assemblyai/stt-3-7-realtime-agent (and its legacy aliases
    assemblyai/universal-3-6-pro, assemblyai/universal-3-5-pro, and
    assemblyai/universal-streaming). Maximum duration of silence in milliseconds
    before forcing an end of turn.
    """

    min_turn_silence: Optional[int] = None
    """
    Available only for assemblyai/stt-3-7-realtime-agent (and its legacy aliases
    assemblyai/universal-3-6-pro, assemblyai/universal-3-5-pro, and
    assemblyai/universal-streaming). Minimum duration of silence in milliseconds
    before a turn can end. Must be less than or equal to max_turn_silence.
    """

    numerals: Optional[bool] = None

    prompt: Optional[str] = None
    """
    Available only for assemblyai/stt-3-7-realtime-agent (and its legacy aliases
    assemblyai/universal-3-6-pro, assemblyai/universal-3-5-pro, and
    assemblyai/universal-streaming). Context about the conversation (domain, names,
    terms) to improve transcription; describe the content, do not give instructions.
    Leave empty unless needed. At most 1750 characters.
    """

    remove_disfluencies: Optional[bool] = None
    """Available only for speechmatics/linden-1.

    When true, filler words such as "um" and "uh" are removed from the transcript.
    Disfluency removal is supported only for `ar`, `cmn`, `da`, `de`, `el`, `en`,
    `es`, `fr`, `he`, `hi`, `hu`, `it`, `ja`, `nl`, `pl`, `pt`, and `ru`, determined
    by the base language (so `en-US`, `en-GB`, `en-AU`, `cmn-Hans`, and `cmn-Hant`
    are supported); for other languages, filler words remain in the transcript.
    """

    smart_format: Optional[bool] = None
