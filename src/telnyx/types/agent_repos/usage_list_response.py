# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = ["UsageListResponse", "UsageListResponseData"]


class UsageListResponseData(BaseModel):
    bytes: Optional[int] = None
    """How many bytes of object files the organization stores."""

    namespaces: Optional[int] = None
    """How many namespaces the organization has."""

    object_files: Optional[int] = None
    """
    How many object files the organization stores; files shared with a fork are one
    file.
    """

    repos: Optional[int] = None
    """How many repositories the organization has."""


class UsageListResponse(Envelope):
    data: Optional[UsageListResponseData] = None  # type: ignore
