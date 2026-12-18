# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["VoiceSampleRetrieveReferenceParams"]


class VoiceSampleRetrieveReferenceParams(TypedDict, total=False):
    language: str
    """
    Clone language to check against the target model, as on
    `POST /voice_clones/from_sample`. Defaults to the voice sample's language,
    mapped to the model's language code. A language the model doesn't support
    returns `422` with `source.pointer` `/language`. On `/audio`, ignored without
    `model_id`.
    """

    model_id: Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"]
    """Target voice clone model.

    Must match `provider`: `telnyx` with `Qwen3TTS`, `Ultra`, or `Bayan`; `minimax`
    with `speech-2.8-turbo`; `resemble` with `Pro`, `Turbo`, or `Urdu`. Any other
    pair returns `422`. On `/reference`, defaults to `Qwen3TTS` for `telnyx` or
    `speech-2.8-turbo` for `minimax`. On `/audio`, omit it to download the full
    stored recording.
    """

    provider: Literal["telnyx", "minimax", "resemble"]
    """Provider of the target model. Defaults to `telnyx`."""
