# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["MessageWhatsappParams"]


class MessageWhatsappParams(TypedDict, total=False):
    from_: Required[Annotated[str, PropertyInfo(alias="from")]]
    """Phone number in +E.164 format associated with Whatsapp account"""

    to: Required[str]
    """
    Recipient phone number in +E.164 format, or the business-scoped user ID (BSUID)
    of a WhatsApp user who hides their phone number, for example
    `US.13491208655302741918`. Authentication templates cannot be sent to a BSUID.
    """

    whatsapp_message: Required["WhatsappMessageContentParam"]

    messaging_profile_id: str
    """Messaging profile ID - required if the 'from' number is not SMS-enabled"""

    type: Literal["WHATSAPP"]
    """Message type - must be set to "WHATSAPP" """

    webhook_failover_url: str
    """
    The failover URL where webhooks related to this message will be sent if the
    primary `webhook_url` is unreachable.
    """

    webhook_url: str
    """The URL where webhooks related to this message will be sent."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]


from .whatsapp_message_content_param import WhatsappMessageContentParam
