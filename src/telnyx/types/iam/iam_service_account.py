# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["IamServiceAccount"]


class IamServiceAccount(BaseModel):
    id: str
    """The service account's ID."""

    action_ids: List[str]
    """Actions the service account holds directly, from before IAM.

    They no longer apply once the organization has enabled IAM.
    """

    created_at: datetime
    """When the service account was created."""

    description: Optional[str] = None
    """What the service account is for."""

    name: str
    """The service account's name, unique among the organization's service accounts."""

    organization_id: str
    """The organization the service account belongs to."""

    record_type: Literal["service_account"]
    """Identifies the type of the resource."""

    role_ids: List[str]
    """Telnyx roles the service account holds directly, from before IAM.

    These are not IAM roles, and they no longer apply once the organization has
    enabled IAM.
    """

    status: Literal["active", "inactive"]
    """`inactive` once the service account is disabled.

    Its tokens authenticate only while it is `active`.
    """

    updated_at: datetime
    """When the service account was last changed."""
