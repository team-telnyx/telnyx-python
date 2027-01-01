# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["VoiceSampleRetrieveReferenceResponse", "Data"]


class Data(BaseModel):
    """
    The exact reference audio and transcript a voice clone with this model would use.
    """

    duration_s: Optional[float] = None
    """Duration of the cut in seconds."""

    api_model_id: Optional[str] = FieldInfo(alias="model_id", default=None)
    """Target model."""

    provider: Optional[str] = None
    """Provider of the target model."""

    record_type: Optional[Literal["voice_sample_reference"]] = None
    """Identifies the resource type."""

    ref_text: Optional[str] = None
    """
    Transcript the clone would use: the sample's own `ref_text` when the cut keeps
    the whole sample, otherwise an automatic transcript of the cut. Empty for models
    that do not use a transcript, or when automatic transcription is needed but
    unavailable in this region.
    """

    voice_sample_id: Optional[str] = None
    """UUID of the voice sample."""


class VoiceSampleRetrieveReferenceResponse(BaseModel):
    """Response envelope for a voice sample reference preview."""

    data: Optional[Data] = None
    """
    The exact reference audio and transcript a voice clone with this model would
    use.
    """
