# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["EmergencySettings"]


class EmergencySettings(BaseModel):
    """The emergency services settings for a phone number."""

    emergency_address_id: Optional[str] = None
    """Identifies the address to be used with emergency services."""

    emergency_enabled: Optional[bool] = None
    """Allows you to enable or disable emergency services on the phone number.

    In order to enable emergency services, you must also set an
    emergency_address_id.
    """

    emergency_status: Optional[
        Literal["disabled", "active", "provisioning", "deprovisioning", "provisioning-failed"]
    ] = None
    """Represents the state of the number regarding emergency activation."""
