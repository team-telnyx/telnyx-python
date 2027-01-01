# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["RepoListParams"]


class RepoListParams(TypedDict, total=False):
    cursor: str
    """
    Opaque continuation token from a previous page's meta.next_cursor; the page
    starts with the first repository named after the cursor's repository.
    """

    direction: Literal["asc", "desc"]
    """The order of the sort field: asc or desc."""

    limit: int
    """Page size; must be an integer between 1 and 200."""

    search: str
    """Keep only the repositories whose name or description contains this text."""

    sort: Literal["created_at", "updated_at", "last_push_at", "name"]
    """The field the page is ordered by. The order within one sort value is by name."""
