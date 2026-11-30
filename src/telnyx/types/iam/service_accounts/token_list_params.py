# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["TokenListParams"]


class TokenListParams(TypedDict, total=False):
    filter_name_contains: Annotated[str, PropertyInfo(alias="filter[name][contains]")]
    """Keeps the tokens whose name contains this text, without regard to case."""

    filter_status: Annotated[List[Literal["active", "inactive", "expired"]], PropertyInfo(alias="filter[status]")]
    """Keeps the tokens with these statuses.

    One value, or several separated by commas.
    """

    filter_tags_overlaps: Annotated[SequenceNotStr[str], PropertyInfo(alias="filter[tags][overlaps]")]
    """Keeps the tokens with at least one of these tags.

    Repeat the parameter for each tag.
    """

    filter_used: Annotated[bool, PropertyInfo(alias="filter[used]")]
    """
    `true` keeps the tokens that have authenticated a request, and `false` the
    tokens never used.
    """

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """The page to return, counting from 1."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The number of results per page."""
