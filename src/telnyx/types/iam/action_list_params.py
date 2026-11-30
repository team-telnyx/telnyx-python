# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ActionListParams"]


class ActionListParams(TypedDict, total=False):
    filter_path: Annotated[str, PropertyInfo(alias="filter[path]")]
    """Keeps the actions with an operation at exactly this path."""

    filter_path_contains: Annotated[str, PropertyInfo(alias="filter[path][contains]")]
    """Keeps the actions with an operation whose path contains this text."""

    filter_product_id: Annotated[str, PropertyInfo(alias="filter[product_id]")]
    """Keeps the actions of one product."""

    filter_search: Annotated[str, PropertyInfo(alias="filter[search]")]
    """Matches the action ID, its description, or the path of an operation it covers."""

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """The page to return, counting from 1."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The number of results per page."""
