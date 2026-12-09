# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["PortingOrderRequirement"]


class PortingOrderRequirement(BaseModel):
    field_type: Optional[Literal["document", "textual", "action"]] = None
    """Type of value expected on field_value field"""

    field_value: Optional[str] = None
    """
    Satisfying value for this requirement: the associated document's ID for document
    requirements, the caller-provided text (for example an account number) for
    textual requirements, or null for action requirements. Null, empty, or
    whitespace-only while the requirement is missing.
    """

    missing: Optional[bool] = None
    """
    True when a required requirement is still in requirement-info-pending status
    with no usable field value (null, empty, or whitespace-only). Bypassed
    requirements (required: false) are never missing.
    """

    record_type: Optional[str] = None
    """Identifies the type of the resource."""

    required: Optional[bool] = None
    """
    Whether the requirement must be satisfied before the porting order can be
    submitted.
    """

    requirement_status: Optional[
        Literal["requirement-info-pending", "requirement-info-under-review", "requirement-info-exception", "approved"]
    ] = None
    """Status of the requirement"""

    requirement_type_id: Optional[str] = None
    """Identifies the requirement type that meets this requirement"""
