# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["MeetingBotLogin"]


class MeetingBotLogin(BaseModel):
    """One bot account in a login group.

    Passwords, certificates, and private keys are never returned.
    """

    id: str
    """Login ID."""

    consecutive_sign_in_failures: int
    """Failed sign-ins since the last success or upload."""

    created_at: datetime

    email: str
    """The account's address, lowercased."""

    is_active: bool
    """Whether sessions can use the login."""

    last_sign_in_failed_at: Optional[datetime] = None
    """When a sign-in with the login last failed."""

    last_sign_in_succeeded_at: Optional[datetime] = None
    """When a sign-in with the login last succeeded."""

    last_used_at: Optional[datetime] = None
    """When a session last used the login."""

    status: Literal["unused", "ready", "failing"]
    """`unused`: no sign-in attempted yet.

    `ready`: the last sign-in succeeded, or only one has failed since. `failing`:
    two or more sign-ins failed in a row; fix the account and upload the login again
    to reset it.
    """

    updated_at: datetime

    workspace_domain: Optional[str] = None
    """
    Google Meet only: the Workspace domain whose single sign-on profile trusts the
    uploaded certificate. `null` for Teams.
    """
