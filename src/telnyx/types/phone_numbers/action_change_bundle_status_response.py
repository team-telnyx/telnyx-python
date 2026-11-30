# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel
from .numbers_phone_number_with_voice_settings import NumbersPhoneNumberWithVoiceSettings

__all__ = ["ActionChangeBundleStatusResponse"]


class ActionChangeBundleStatusResponse(BaseModel):
    data: Optional[NumbersPhoneNumberWithVoiceSettings] = None
