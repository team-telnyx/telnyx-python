# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["DeepgramFluxConfigParam"]


class DeepgramFluxConfigParam(TypedDict, total=False):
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
