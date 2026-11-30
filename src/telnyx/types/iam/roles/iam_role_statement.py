# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel

__all__ = ["IamRoleStatement"]


class IamRoleStatement(BaseModel):
    id: str
    """The statement's ID."""

    actions: List[str]
    """Action IDs, wildcards such as `number_order.*`, or `*`."""

    created_at: datetime
    """When the statement was created."""

    effect: Literal["allow", "deny"]
    """Whether the statement allows or denies its actions."""

    record_type: Literal["iam_role_statement"]
    """Identifies the type of the resource."""

    role_id: str
    """The role the statement belongs to."""

    updated_at: datetime
    """When the statement was last changed."""
