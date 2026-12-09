# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["QualityListParams"]


class QualityListParams(TypedDict, total=False):
    assistant_id: str
    """Only calls handled by this assistant."""

    assistant_version_id: str
    """Only calls that ran this assistant version."""

    ended_at_gte: Annotated[Union[str, datetime], PropertyInfo(alias="ended_at[gte]", format="iso8601")]
    """Only calls that ended at or after this time (ISO 8601)."""

    ended_at_lte: Annotated[Union[str, datetime], PropertyInfo(alias="ended_at[lte]", format="iso8601")]
    """Only calls that ended at or before this time (ISO 8601)."""

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """Page number (1-based)."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """Records per page."""
