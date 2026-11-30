# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["APIKeyListParams"]


class APIKeyListParams(TypedDict, total=False):
    filter_status: Annotated[List[Literal["active", "inactive"]], PropertyInfo(alias="filter[status]")]
    """Keeps the keys with these statuses. One value, or several separated by commas."""

    filter_status_ne: Annotated[Literal["active", "inactive"], PropertyInfo(alias="filter[status][ne]")]
    """Leaves out the keys with this status."""

    filter_user_id: Annotated[str, PropertyInfo(alias="filter[user_id]")]
    """Keeps the keys of this user."""

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """The page to return, counting from 1."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The number of results per page."""
