# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from .iam_v2_api_key_rules import IamV2APIKeyRules
from .iam_service_account_token_rules import IamServiceAccountTokenRules

__all__ = ["IamSettings"]


class IamSettings(BaseModel):
    enabled: bool
    """
    Whether IAM is enabled, so that granted roles decide what the organization's
    users and service accounts may do.
    """

    organization_id: str
    """The organization the settings belong to."""

    record_type: Literal["iam_settings"]
    """Identifies the type of the resource."""

    service_account_token_rules: IamServiceAccountTokenRules

    updated_at: Optional[datetime] = None
    """When the settings were last changed. `null` until they are first changed."""

    v2_api_key_rules: IamV2APIKeyRules
