# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from datetime import datetime

from ...._models import BaseModel

__all__ = ["RepoRetrieveTokensResponse", "Data", "Meta"]


class Data(BaseModel):
    id: str
    """The identifier of the token, used to revoke it."""

    created_at: datetime
    """The moment the token was minted."""

    expires_at: datetime
    """The moment the token expires."""

    scope: str
    """The scope of the token, read or write."""

    state: str
    """The state of the token at the time of the request: active, expired or revoked."""


class Meta(BaseModel):
    page_number: int
    """The 1-based number of this page."""

    page_size: int
    """The page size this page was asked for."""

    total_pages: int
    """The number of pages the whole matching list fills."""

    total_results: int
    """The number of tokens in the whole matching list."""


class RepoRetrieveTokensResponse(BaseModel):
    data: List[Data]

    meta: Meta
