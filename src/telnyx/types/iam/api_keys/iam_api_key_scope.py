# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["IamAPIKeyScope"]


class IamAPIKeyScope(BaseModel):
    id: str
    """The scope statement's ID."""

    actions: List[str]
    """Action IDs, wildcards such as `number_order.*`, or `*`."""

    api_key_id: str
    """The API key the statement narrows."""

    created_at: datetime
    """When the statement was created."""

    effect: Literal["allow", "deny"]
    """Whether the statement allows or denies its actions to the key."""

    record_type: Literal["api_key_scope"]
    """Identifies the type of the resource."""

    updated_at: datetime
    """When the statement was last changed."""
