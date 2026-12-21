# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .meeting_bot_login_groups.meeting_bot_login import MeetingBotLogin

__all__ = ["MeetingBotLoginGroup"]


class MeetingBotLoginGroup(BaseModel):
    id: str
    """Login group ID: `blg_` followed by 16 letters or digits."""

    created_at: datetime

    logins: List[MeetingBotLogin]

    name: str
    """Group name, unique per platform within the account."""

    platform: Literal["google_meet", "teams"]
    """The meeting platform the group's accounts sign in to."""
