# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["MessageSendParams"]


class MessageSendParams(TypedDict, total=False):
    to: Required[str]
    """Receiving address (+E.164 formatted phone number or short code)."""

    auto_detect: bool
    """
    When `true`, rejects the request with error `40328` if `text` is longer than 765
    characters and can be encoded as GSM-7, or longer than 670 characters otherwise.
    This is a character limit on `text` as submitted, before `encoding` or smart
    encoding is applied, not a count of the parts the message is sent in. Not
    applied to MMS or to messages sent from an alphanumeric sender ID.
    """

    encoding: Literal["auto", "gsm7", "ucs2"]
    """Encoding to use for the message.

    `auto` (default) uses smart encoding to automatically select the most efficient
    encoding. `gsm7` forces GSM-7 encoding (returns 400 if message contains
    characters that cannot be encoded). `ucs2` forces UCS-2 encoding and disables
    smart encoding. When set, this overrides the messaging profile's
    `smart_encoding` setting.
    """

    from_: Annotated[str, PropertyInfo(alias="from")]
    """
    Sending address (+E.164 formatted phone number, alphanumeric sender ID, or short
    code).

    **Required if sending with a phone number, short code, or alphanumeric sender
    ID.**
    """

    media_urls: SequenceNotStr[str]
    """A list of media URLs. The total media size must be less than 1 MB.

    **Required for MMS**
    """

    messaging_profile_id: str
    """Unique identifier for a messaging profile.

    **Required if sending via number pool or with an alphanumeric sender ID.**
    """

    send_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """
    ISO 8601 formatted date indicating when to send the message - accurate up till a
    minute.
    """

    subject: str
    """Subject of multimedia message"""

    text: str
    """Message body (i.e., content) as a non-empty string.

    **Required for SMS**
    """

    type: Literal["SMS", "MMS"]
    """The protocol for sending the message, either SMS or MMS."""

    use_profile_webhooks: bool
    """
    If the profile this number is associated with has webhooks, use them for
    delivery notifications. If webhooks are also specified on the message itself,
    they will be attempted first, then those on the profile.
    """

    webhook_failover_url: str
    """
    The failover URL where webhooks related to this message will be sent if sending
    to the primary URL fails.
    """

    webhook_url: str
    """The URL where webhooks related to this message will be sent."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]
