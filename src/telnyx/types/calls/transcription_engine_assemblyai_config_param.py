# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["TranscriptionEngineAssemblyaiConfigParam"]


class TranscriptionEngineAssemblyaiConfigParam(TypedDict, total=False):
    interim_results: bool
    """Whether to send also interim results.

    If set to false, only final results will be sent.
    """

    transcription_engine: Literal["AssemblyAI"]
    """Engine identifier for AssemblyAI transcription service"""

    transcription_model: Literal[
        "assemblyai/stt-3-7-realtime-agent",
        "assemblyai/universal-3-6-pro",
        "assemblyai/universal-3-5-pro",
        "assemblyai/universal-streaming",
    ]
    """The model to use for transcription.

    `assemblyai/stt-3-7-realtime-agent` is the AssemblyAI STT-3.7 Realtime Agent
    model. `assemblyai/universal-3-6-pro`, `assemblyai/universal-3-5-pro` (the
    default), and `assemblyai/universal-streaming` are legacy aliases that run the
    same STT-3.7 Realtime Agent model.
    """
