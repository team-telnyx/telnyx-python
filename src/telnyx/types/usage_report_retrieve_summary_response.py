# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from .._models import BaseModel

__all__ = ["UsageReportRetrieveSummaryResponse", "Data", "DataCost", "Meta"]


class DataCost(BaseModel):
    """Total cost of one product in one currency"""

    amount: Optional[float] = None
    """Total cost in that currency"""

    currency: Optional[str] = None
    """ISO 4217 currency code"""


class Data(BaseModel):
    """Usage of one product in the time range"""

    costs: Optional[List[DataCost]] = None
    """Total cost per currency. Empty when the product records no cost"""

    product: Optional[str] = None
    """Product name, as accepted by the usage reports endpoint"""

    record_count: Optional[int] = None
    """Number of usage records"""


class Meta(BaseModel):
    """The time range the summary covers, widened to whole UTC hours"""

    end_time: Optional[str] = None
    """End of the range counted (exclusive). UTC, YYYY-MM-DDThh:mm:ss.fffZ"""

    start_time: Optional[str] = None
    """Start of the range counted (inclusive). UTC, YYYY-MM-DDThh:mm:ss.fffZ"""


class UsageReportRetrieveSummaryResponse(BaseModel):
    data: Optional[List[Data]] = None

    meta: Optional[Meta] = None
    """The time range the summary covers, widened to whole UTC hours"""
