# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["MessageSendGroupMmsParams"]


class MessageSendGroupMmsParams(TypedDict, total=False):
    from_: Required[Annotated[str, PropertyInfo(alias="from")]]
    """Phone number, in +E.164 format, used to send the message."""

    to: Required[SequenceNotStr[str]]
    """A list of destinations. No more than 8 destinations are allowed."""

    media_urls: SequenceNotStr[str]
    """A list of media URLs.

    The sum of the sizes of all `media_url`s must be no more than 5 MiB.
    """

    subject: str
    """Subject of multimedia message"""

    tags: SequenceNotStr[str]
    """A list of user-defined tags to help organize and report on messages."""

    text: str
    """Message body (i.e., content) as a non-empty string."""

    use_profile_webhooks: bool
    """
    If the profile this number is associated with has webhooks, use them for
    delivery notifications. If webhooks are also specified on the message itself,
    they will be attempted first, then those on the profile.
    """

    validity_period_secs: float
    """The number of milliseconds for which the message is valid for delivery.

    Note: despite the field name, the value is in **milliseconds**. Defaults to
    3600000 (1 hour).
    """

    webhook_failover_url: str
    """
    The failover URL where webhooks related to this message will be sent if sending
    to the primary URL fails.
    """

    webhook_url: str
    """The URL where webhooks related to this message will be sent."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
