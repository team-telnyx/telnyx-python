# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["ExternalVettingListParams"]


class ExternalVettingListParams(TypedDict, total=False):
    vetting_status: Annotated[
        List[Literal["PENDING", "UNSCORE", "ACTIVE", "FAILED", "EXPIRED"]], PropertyInfo(alias="vettingStatus")
    ]
    """Filter vetting records by status.

    Repeat the parameter to include multiple statuses, for example
    `?vettingStatus=ACTIVE&vettingStatus=EXPIRED`.
    """
