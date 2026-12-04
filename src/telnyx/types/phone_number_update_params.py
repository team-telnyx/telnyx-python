# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["PhoneNumberUpdateParams"]


class PhoneNumberUpdateParams(TypedDict, total=False):
    billing_group_id: str
    """Identifies the billing group associated with the phone number."""

    connection_id: str
    """Identifies the connection associated with the phone number."""

    customer_reference: str
    """A customer reference string for customer look ups."""

    deletion_lock_enabled: bool
    """Enables deletion lock for the phone number.

    The lock can be disabled by setting this field to false through PATCH
    /phone_numbers/{id}.
    """

    external_pin: str
    """
    If someone attempts to port your phone number away from Telnyx and your phone
    number has an external PIN set, we will attempt to verify that you provided the
    correct external PIN to the winning carrier. Note that not all carriers
    cooperate with this security mechanism.
    """

    hd_voice_enabled: bool
    """Indicates whether HD voice is enabled for this number."""

    noise_suppression: Literal["inbound", "outbound", "both", "disabled"]
    """Direction in which noise suppression is applied, or disabled."""

    tags: SequenceNotStr[str]
    """A list of user-assigned tags to help organize phone numbers."""
