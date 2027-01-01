# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["TokenCreateResponse", "TokenCreateResponseData"]


class TokenCreateResponseData(BaseModel):
    id: str
    """The identifier of the token, used to revoke it."""

    expires_at: datetime
    """The moment the token expires."""

    plaintext: str
    """The plaintext token, shown exactly once."""

    scope: str
    """The scope of the token, read or write."""


class TokenCreateResponse(Envelope):
    data: Optional[TokenCreateResponseData] = None  # type: ignore
