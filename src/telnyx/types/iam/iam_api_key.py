# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["IamAPIKey"]


class IamAPIKey(BaseModel):
    id: str
    """The API key's ID, starting with `KEY`.

    It is the part of the key before the `_`.
    """

    created_at: datetime
    """When the key was created."""

    expires_at: Optional[datetime] = None
    """When the key expires. `null` for a key that never expires."""

    last_used_at: Optional[datetime] = None
    """When the key last authenticated a request. `null` until it is used."""

    organization_id: str
    """The organization the key belongs to."""

    record_type: Literal["api_key"]
    """Identifies the type of the resource."""

    status: Literal["active", "inactive", "expired", "deleted"]
    """The key's status."""

    tags: List[str]
    """Labels the key's user set on it."""

    updated_at: datetime
    """When the key was last changed."""

    user_id: str
    """The user the key belongs to."""
