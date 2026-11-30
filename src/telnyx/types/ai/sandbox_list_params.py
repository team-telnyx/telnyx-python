# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["SandboxListParams"]


class SandboxListParams(TypedDict, total=False):
    name: str
    """Exact sandbox name."""

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """Page number (1-based)."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """Number of items per page (max 100)."""

    state: List["SandboxState"]
    """One or more states (repeat the parameter).

    Without it, only non-terminated sandboxes are listed.
    """

    tag: Dict[str, str]
    """Filter by tags: `tag[<key>]=<value>`, repeatable; every given tag must match."""


from .sandbox_state import SandboxState
