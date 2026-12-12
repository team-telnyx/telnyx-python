# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["IamError", "Meta", "Source"]


class Meta(BaseModel):
    denied_role_ids: Optional[List[str]] = None
    """
    The granted roles whose deny statements refused the request, when a role refused
    it.
    """

    url: Optional[str] = None
    """The documentation page for the error code."""


class Source(BaseModel):
    """The part of the request that caused the error."""

    pointer: Optional[str] = None
    """A JSON pointer to the field that caused the error."""

    value: Optional[object] = None
    """The value that caused the error."""


class IamError(BaseModel):
    code: str
    """The Telnyx error code."""

    title: str
    """A short summary of the error."""

    detail: Optional[str] = None
    """What went wrong."""

    meta: Optional[Meta] = None

    source: Optional[Source] = None
    """The part of the request that caused the error."""
