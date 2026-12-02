# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["DeepgramNova2SpecialtyConfigParam"]


class DeepgramNova2SpecialtyConfigParam(TypedDict, total=False):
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


from .deepgram_english_transcription_language import DeepgramEnglishTranscriptionLanguage
