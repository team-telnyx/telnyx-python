# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["IamGrant"]


class IamGrant(BaseModel):
    id: str
    """The grant's ID."""

    created_at: datetime
    """When the grant was created."""

    organization_id: str
    """The organization the grant belongs to."""

    principal_id: str
    """
    The ID of the user, service account, or Mission Control organization group (UUID
    from `GET /v2/organizations/groups`), in lower case as the API returns it.
    """

    principal_type: Literal["user", "service_account", "group"]
    """Whether the principal is a user, a service account, or a group."""

    record_type: Literal["iam_grant"]
    """Identifies the type of the resource."""

    role_id: str
    """The granted role."""

    updated_at: datetime
    """When the grant was last changed."""
