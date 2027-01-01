# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .phone_number_with_embedded_voice_settings import PhoneNumberWithEmbeddedVoiceSettings

__all__ = ["ActionUpdateDisablePidfloMimeResponse"]


class ActionUpdateDisablePidfloMimeResponse(BaseModel):
    data: PhoneNumberWithEmbeddedVoiceSettings
