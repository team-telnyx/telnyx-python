# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ServiceAccountListParams"]


class ServiceAccountListParams(TypedDict, total=False):
    filter_name_contains: Annotated[str, PropertyInfo(alias="filter[name][contains]")]
    """
    Keeps the service accounts whose name contains this text, without regard to
    case.
    """

    filter_status: Annotated[List[Literal["active", "inactive"]], PropertyInfo(alias="filter[status]")]
    """Keeps the service accounts with these statuses.

    One value, or several separated by commas.
    """

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """The page to return, counting from 1."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The number of results per page."""
