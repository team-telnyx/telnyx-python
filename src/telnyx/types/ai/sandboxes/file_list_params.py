# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["FileListParams"]


class FileListParams(TypedDict, total=False):
    path: Required[str]
    """Absolute path inside the sandbox, e.g.

    `/app/out.txt`, at most 4096 bytes in UTF-8.
    """

    list: bool
    """List the directory at `path` instead."""

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """Page number (1-based)."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """Number of items per page (max 100)."""
