# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["VoiceCloneListParams"]


class VoiceCloneListParams(TypedDict, total=False):
    filter_importable: Annotated[bool, PropertyInfo(alias="filter[importable]")]
    """
    When `true`, only voice clones that `POST /voice_samples/from_clone` accepts:
    uploaded clones with their own stored audio that do not back a voice sample yet.
    """

    filter_model_id: Annotated[
        Literal["Qwen3TTS", "Ultra", "Bayan", "speech-2.8-turbo", "Pro", "Turbo", "Urdu"],
        PropertyInfo(alias="filter[model_id]"),
    ]
    """Filter by TTS model. Case-insensitive."""

    filter_name: Annotated[str, PropertyInfo(alias="filter[name]")]
    """Case-insensitive substring filter on the name field."""

    filter_provider: Annotated[Literal["telnyx", "minimax", "resemble"], PropertyInfo(alias="filter[provider]")]
    """Filter by voice synthesis provider. Case-insensitive."""

    filter_voice_sample_id: Annotated[str, PropertyInfo(alias="filter[voice_sample_id]")]
    """Only voice clones created from, or turned into, this voice sample.

    A malformed ID returns an empty list.
    """

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """Page number for pagination (1-based)."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """Number of results per page."""

    sort: Literal["name", "-name", "created_at", "-created_at"]
    """Sort order. Prefix with `-` for descending. Defaults to `-created_at`."""
