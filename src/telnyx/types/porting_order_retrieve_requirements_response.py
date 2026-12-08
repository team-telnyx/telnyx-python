# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .pagination_meta import PaginationMeta

__all__ = ["PortingOrderRetrieveRequirementsResponse", "Data", "DataRequirementType", "Meta"]


class DataRequirementType(BaseModel):
    """Identifies the requirement type that meets this requirement"""

    id: Optional[str] = None
    """Identifies the requirement type"""

    acceptance_criteria: Optional[Dict[str, object]] = None
    """The acceptance criteria for the requirement type"""

    description: Optional[str] = None
    """A description of the requirement type"""

    example: Optional[str] = None
    """An example of the requirement type"""

    name: Optional[str] = None
    """The name of the requirement type"""

    type: Optional[str] = None
    """The type of the requirement type"""


class Data(BaseModel):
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

    requirement_type: Optional[DataRequirementType] = None
    """Identifies the requirement type that meets this requirement"""


class Meta(PaginationMeta):
    missing_requirement_type_ids: Optional[List[str]] = None
    """
    Requirement type IDs from the full (unpaginated) requirement list for this
    porting order that are currently missing a value: required requirements still in
    requirement-info-pending status with no usable field value (null, empty, or
    whitespace-only). Bypassed requirements (required: false) are never included.
    """


class PortingOrderRetrieveRequirementsResponse(BaseModel):
    data: Optional[List[Data]] = None

    meta: Optional[Meta] = None
