# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .sub_number_order_phone_number import SubNumberOrderPhoneNumber

__all__ = ["SubNumberOrderUpdateRequirementGroupResponse", "Data", "DataRegulatoryRequirement"]


class DataRegulatoryRequirement(BaseModel):
    field_type: Optional[str] = None

    record_type: Optional[str] = None

    requirement_id: Optional[str] = None


class Data(BaseModel):
    id: Optional[str] = None

    country_code: Optional[str] = None

    created_at: Optional[datetime] = None

    customer_reference: Optional[str] = None

    is_block_sub_number_order: Optional[bool] = None

    order_request_id: Optional[str] = None

    phone_number_type: Optional[str] = None

    phone_numbers: Optional[List[SubNumberOrderPhoneNumber]] = None

    phone_numbers_count: Optional[int] = None

    record_type: Optional[str] = None

    regulatory_requirements: Optional[List[DataRegulatoryRequirement]] = None

    requirements_met: Optional[bool] = None

    status: Optional[str] = None

    updated_at: Optional[datetime] = None


class SubNumberOrderUpdateRequirementGroupResponse(BaseModel):
    data: Optional[Data] = None
