# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["RemediationPerNumberResults"]


class RemediationPerNumberResults(BaseModel):
    """Per-category buckets of phone numbers, populated once results are available.

    Empty lists are kept (not omitted) so consumers can iterate without null-checking each key.
    """

    ineligible: Optional[List[str]] = None
    """
    Numbers the reputation partner did not re-review because it had already reviewed
    them within the previous 60 days (already reviewed). The cooldown is measured
    from the partner's most recent review, not the API submission date. This array
    identifies the numbers but does not include their last-review or re-eligibility
    dates.
    """

    not_flagged: Optional[List[str]] = None
    """
    The reputation partner reported no prior spam label for the number (no prior
    spam label).
    """

    refused: Optional[List[str]] = None
    """
    The reputation partner reviewed the number and declined the redress request
    (redress declined); the number remains flagged.
    """

    remediated: Optional[List[str]] = None
    """
    The reputation partner approved redress (redress approved) or reported that the
    number had already been redressed recently (already recently redressed). This
    does not guarantee removal from every spam list.
    """

    requires_review: Optional[List[str]] = None
    """
    The number needs further review, or the partner response did not match a
    recognized outcome.
    """
