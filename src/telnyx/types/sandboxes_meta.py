# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .._models import BaseModel

__all__ = ["SandboxesMeta"]


class SandboxesMeta(BaseModel):
    """Pagination metadata for page-number lists (`page[number]` / `page[size]`)."""

    page_number: int
    """The page returned (1-based)."""

    page_size: int
    """Items per page."""

    total_pages: int
    """Number of pages."""

    total_results: int
    """Number of items across all pages."""
