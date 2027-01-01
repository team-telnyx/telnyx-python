# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["VoiceCloneFromSampleParams"]


class VoiceCloneFromSampleParams(TypedDict, total=False):
    name: Required[str]
    """Name for the voice clone.

    Must not be blank and must be unique per organization and provider.
    """

    voice_sample_id: Required[str]
    """UUID of the voice sample to clone from."""

    gender: Literal["male", "female", "neutral"]
    """Gender of the voice clone."""

    label: str
    """Optional custom label describing the voice style."""

    language: str
    """Clone language.

    Defaults to the voice sample's language, mapped to the model's language code
    (for example `en` becomes `en-US` for Resemble `Pro`). A language the model
    doesn't support returns `422`.
    """

    model_id: Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"]
    """Model to clone with.

    Valid `provider` and `model_id` pairs: `telnyx` with `Qwen3TTS`, `Ultra`, or
    `Bayan`; `minimax` with `speech-2.8-turbo`; `resemble` with `Pro`, `Turbo`, or
    `Urdu`. Any other pair returns `422`. Defaults to `Qwen3TTS` for `telnyx` or
    `speech-2.8-turbo` for `minimax`; required for `resemble`.
    """

    provider: Literal["telnyx", "minimax", "resemble"]
    """Voice clone provider. Defaults to `telnyx`."""

    ref_text: str
    """Exact transcript of this model's cut, overriding the automatic one.

    Preview the cut and its transcript with `GET /voice_samples/{id}/reference`.
    When omitted, the sample's own `ref_text` is used if the cut keeps the whole
    sample; otherwise the cut is transcribed automatically, in US data locality
    only. Bayan needs a transcript, so outside US data locality pass `ref_text`
    unless the sample's own `ref_text` applies.
    """
