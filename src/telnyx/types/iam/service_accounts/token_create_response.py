# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["TokenCreateResponse", "Data"]


class Data(BaseModel):
    id: str
    """The token's ID, starting with `SAT`."""

    token: str
    """The token's value, `<id>_<secret>`. It is returned only in this response."""

    created_at: datetime
    """When the token was created."""

    expires_at: Optional[datetime] = None
    """When the token expires. `null` for a token that never expires."""

    last_used_at: Optional[datetime] = None
    """When the token last authenticated a request. `null` until it is used."""

    name: str
    """The token's name, unique among the service account's tokens."""

    record_type: Literal["service_account_token"]
    """Identifies the type of the resource."""

    service_account_id: str
    """The service account the token belongs to."""

    status: Literal["active", "inactive", "expired"]
    """
    `inactive` once the token is deactivated, and `expired` once its `expires_at`
    has passed.
    """

    tags: List[str]
    """Labels for grouping and filtering tokens."""

    updated_at: datetime
    """When the token was last changed."""


class TokenCreateResponse(BaseModel):
    data: Data
