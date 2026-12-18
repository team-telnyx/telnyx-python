# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .call_recording import CallRecording
from .media_features import MediaFeatures
from .call_forwarding import CallForwarding
from .numbers_cnam_listing import NumbersCnamListing

__all__ = ["NumbersPhoneNumberWithVoiceSettings", "Emergency"]


class Emergency(BaseModel):
    """The emergency services settings for a phone number."""

    emergency_address_id: Optional[str] = None
    """Identifies the address to be used with emergency services."""

    emergency_enabled: Optional[bool] = None
    """Allows you to enable or disable emergency services on the phone number.

    In order to enable emergency services, you must also set an
    emergency_address_id.
    """

    emergency_status: Optional[
        Literal["disabled", "active", "provisioning", "deprovisioning", "provisioning-failed"]
    ] = None
    """Represents the state of the number regarding emergency activation."""

    pidflo_mime_enabled: Optional[bool] = None
    """
    Whether dynamic emergency calling with PIDF-LO MIME is enabled for this phone
    number. If the field is omitted, the response does not report this setting.
    """


class NumbersPhoneNumberWithVoiceSettings(BaseModel):
    id: Optional[str] = None
    """Identifies the type of resource."""

    call_forwarding: Optional[CallForwarding] = None
    """The call forwarding settings for a phone number."""

    call_recording: Optional[CallRecording] = None
    """The call recording settings for a phone number."""

    caller_id_name_enabled: Optional[bool] = None
    """Enables inbound caller name lookup for calls to this phone number.

    Turning lookup off retains the saved lookup tier.
    """

    caller_id_name_lookup_tier: Optional[Literal["standard", "enhanced"]] = None
    """The inbound caller name lookup tier.

    The initial tier is `standard`. This setting applies when
    `caller_id_name_enabled` is true. The field may be omitted when tier selection
    is unavailable.
    """

    cnam_listing: Optional[NumbersCnamListing] = None
    """The CNAM listing settings for a phone number.

    See the
    [Caller ID & CNAM guide](https://developers.telnyx.com/docs/numbers/phone-numbers/caller-id-cnam)
    for setup steps and coverage details.
    """

    connection_id: Optional[str] = None
    """Identifies the connection associated with this phone number."""

    customer_reference: Optional[str] = None
    """A customer reference string for customer look ups."""

    emergency: Optional[Emergency] = None
    """The emergency services settings for a phone number."""

    inbound_call_screening: Optional[Literal["disabled", "reject_calls", "flag_calls"]] = None
    """
    The inbound_call_screening setting is a phone number configuration option
    variable that allows users to configure their settings to block or flag
    fraudulent calls. It can be set to disabled, reject_calls, or flag_calls. This
    feature has an additional per-number monthly cost associated with it.
    """

    media_features: Optional[MediaFeatures] = None
    """The media features settings for a phone number."""

    phone_number: Optional[str] = None
    """The phone number in +E164 format."""

    record_type: Optional[str] = None
    """Identifies the type of the resource."""

    tech_prefix_enabled: Optional[bool] = None
    """Controls whether a tech prefix is enabled for this phone number."""

    translated_number: Optional[str] = None
    """
    This field allows you to rewrite the destination number of an inbound call
    before the call is routed to you. The value of this field may be any
    alphanumeric value, and the value will replace the number originally dialed.
    """

    usage_payment_method: Optional[Literal["pay-per-minute", "channel"]] = None
    """
    Controls whether a number is billed per minute or uses your concurrent channels.
    """
