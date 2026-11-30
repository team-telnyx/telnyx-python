# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["IamRole"]


class IamRole(BaseModel):
    id: str
    """The role's ID."""

    created_at: datetime
    """When the role was created."""

    description: Optional[str] = None
    """What the role is for."""

    name: str
    """The role's name, unique in the organization without regard to case."""

    organization_id: str
    """The organization the role belongs to."""

    record_type: Literal["iam_role"]
    """Identifies the type of the resource."""

    updated_at: datetime
    """When the role was last changed."""
