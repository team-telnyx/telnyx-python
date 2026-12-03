# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TranscriptionEngineCommunityConfigParam"]


class TranscriptionEngineCommunityConfigParam(TypedDict, total=False):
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
