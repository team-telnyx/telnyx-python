# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["IamSettingsResponse", "Data"]


class Data(BaseModel):
    enabled: bool
    """
    Whether IAM is enabled, so that granted roles decide what the organization's
    users and service accounts may do.
    """

    organization_id: str
    """The organization the settings belong to."""

    record_type: Literal["iam_settings"]
    """Identifies the type of the resource."""

    updated_at: Optional[datetime] = None
    """When the settings were last changed. `null` until they are first changed."""


class IamSettingsResponse(BaseModel):
    data: Data
