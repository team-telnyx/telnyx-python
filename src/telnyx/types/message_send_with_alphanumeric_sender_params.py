# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["MessageSendWithAlphanumericSenderParams"]


class MessageSendWithAlphanumericSenderParams(TypedDict, total=False):
    from_: Required[Annotated[str, PropertyInfo(alias="from")]]
    """A valid alphanumeric sender ID on the user's account."""

    messaging_profile_id: Required[str]
    """The messaging profile ID to use."""

    text: Required[str]
    """The message body."""

    to: Required[str]
    """Receiving address (+E.164 formatted phone number)."""

    tags: SequenceNotStr[str]
    """A list of user-defined tags to help organize and report on messages."""

    use_profile_webhooks: bool
    """If true, use the messaging profile's webhook settings."""

    validity_period_secs: float
    """The number of milliseconds for which the message is valid for delivery.

    Note: despite the field name, the value is in **milliseconds**. Defaults to
    3600000 (1 hour).
    """

    webhook_failover_url: Optional[str]
    """Failover callback URL for delivery status updates."""

    webhook_url: Optional[str]
    """Callback URL for delivery status updates."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
