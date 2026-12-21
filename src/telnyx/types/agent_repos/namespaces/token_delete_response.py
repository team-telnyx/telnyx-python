# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["TokenDeleteResponse", "TokenDeleteResponseData"]


class TokenDeleteResponseData(BaseModel):
    id: str
    """The identifier of the revoked token."""


class TokenDeleteResponse(Envelope):
    data: Optional[TokenDeleteResponseData] = None  # type: ignore
