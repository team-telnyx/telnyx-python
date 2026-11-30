# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel

__all__ = ["IamPaginationMeta"]


class IamPaginationMeta(BaseModel):
    page_number: int
    """The page returned, counting from 1."""

    page_size: int
    """The number of results per page."""

    total_pages: int
    """The number of pages."""

    total_results: int
    """The number of results across all pages."""
