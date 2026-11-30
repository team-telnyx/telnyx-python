# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["FaxFailed", "Data", "DataPayload", "Meta"]


class DataPayload(BaseModel):
    client_state: Optional[str] = None
    """State received from a command."""

    connection_id: Optional[str] = None
    """The ID of the connection used to send the fax."""

    direction: Optional[Literal["inbound", "outbound"]] = None
    """The direction of the fax."""

    failure_reason: Optional[str] = None
    """Customer-facing cause of the fax failure.

    Mapped from the more granular `internal_failure_reason`. For the possible
    values, see
    [Possible failure reasons](https://developers.telnyx.com/docs/programmable-fax/send-a-fax-api#possible-failure-reasons).
    """

    fax_id: Optional[str] = None
    """Identifies the fax."""

    from_: Optional[str] = FieldInfo(alias="from", default=None)
    """The phone number, in E.164 format, the fax will be sent from."""

    internal_failure_reason: Optional[str] = None
    """Internal, more granular cause of the fax failure.

    Useful for deeper debugging beyond the customer-facing `failure_reason`.
    """

    media_name: Optional[str] = None
    """The media_name used for the fax's media.

    Must point to a file previously uploaded to api.telnyx.com/v2/media by the same
    user/organization. Supported formats: PDF, TIFF, JPEG, PNG, DOC, DOCX, RTF, and
    TXT. media_name and media_url/contents can't be submitted together.
    """

    original_media_url: Optional[str] = None
    """The original URL to the PDF used for the fax's media.

    If media_name was supplied, this is omitted
    """

    status: Optional[Literal["failed"]] = None
    """The status of the fax."""

    to: Optional[str] = None
    """The phone number, in E.164 format, the fax will be sent to or SIP URI"""

    user_id: Optional[str] = None
    """Identifier of the user to whom the fax belongs"""


class Data(BaseModel):
    id: Optional[str] = None
    """Identifies the type of resource."""

    event_type: Optional[Literal["fax.failed"]] = None
    """The type of event being delivered."""

    occurred_at: Optional[datetime] = None
    """ISO 8601 datetime of when the event occurred."""

    payload: Optional[DataPayload] = None

    record_type: Optional[Literal["event"]] = None
    """Identifies the type of the resource."""


class Meta(BaseModel):
    """Metadata about the webhook delivery."""

    attempt: Optional[int] = None
    """The delivery attempt number."""

    delivered_to: Optional[str] = None
    """The URL the webhook was delivered to."""


class FaxFailed(BaseModel):
    data: Optional[Data] = None

    meta: Optional[Meta] = None
    """Metadata about the webhook delivery."""
