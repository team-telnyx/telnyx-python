# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["PortingAdditionalDocument"]


class PortingAdditionalDocument(BaseModel):
    id: Optional[str] = None
    """Uniquely identifies this additional document"""

    content_type: Optional[str] = None
    """The content type of the related document."""

    created_at: Optional[datetime] = None
    """ISO 8601 formatted date indicating when the resource was created."""

    document_id: Optional[str] = None
    """Identifies the associated document"""

    document_type: Optional[Literal["loa", "invoice", "csr", "other"]] = None
    """Identifies the type of additional document"""

    filename: Optional[str] = None
    """The filename of the related document."""

    porting_order_id: Optional[str] = None
    """Identifies the associated porting order"""

    record_type: Optional[str] = None
    """Identifies the type of the resource."""

    reject_details: Optional[str] = None
    """
    Human-readable detail matching reject_reason; null unless validation_status is
    rejected.
    """

    reject_reason: Optional[
        Literal[
            "blank_or_unreadable", "unsupported_format", "corrupted_file", "data_mismatch", "download_failed", "other"
        ]
    ] = None
    """
    Structured reason the document was rejected; null unless validation_status is
    rejected. other is used only for documents too large for automated processing
    (upload a smaller file or contact support).
    """

    updated_at: Optional[datetime] = None
    """ISO 8601 formatted date indicating when the resource was updated."""

    validation_status: Optional[Literal["pending", "validated", "validated_with_warnings", "rejected"]] = None
    """Document validation outcome.

    pending: the document passed sync checks and awaits a possible async AI verdict,
    or sync validation failed open on a newly inserted row (transient download error
    or unexpected exception — sync checks not known to have passed). An async
    verdict is possible only when the porting order is not in draft status, the
    document_validation_worker feature flag is enabled, the document type is invoice
    or csr, the row is not a re-upload conflict, and enqueue succeeded — otherwise
    the row keeps its sync verdict (pending stays pending; rejected stays rejected).
    Sync validation produces only pending or rejected; validated and
    validated_with_warnings are produced exclusively by the async validator.
    rejected is the document's most recent validation outcome — fix per
    reject_details and re-upload under a NEW document_id (re-posting the same
    porting_order_id + document_id + document_type is a conflict: the stored verdict
    is preserved and no new validation is enqueued) — and is not guaranteed
    permanent: a later successful async pass can overwrite it. Transient async
    download failures preserve the stored verdict.
    """
