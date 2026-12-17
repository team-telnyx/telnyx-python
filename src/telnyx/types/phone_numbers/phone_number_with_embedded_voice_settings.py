# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..numbers_phone_number_detailed import NumbersPhoneNumberDetailed
from .numbers_phone_number_with_voice_settings import NumbersPhoneNumberWithVoiceSettings

__all__ = ["PhoneNumberWithEmbeddedVoiceSettings"]


class PhoneNumberWithEmbeddedVoiceSettings(NumbersPhoneNumberDetailed):
    voice: NumbersPhoneNumberWithVoiceSettings
