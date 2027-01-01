# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["NamespaceListParams"]


class NamespaceListParams(TypedDict, total=False):
    cursor: str
    """the next_cursor of a previous page; absent for the first page"""

    limit: int
    """page size, an integer from 1 to 200; the default is 50"""
