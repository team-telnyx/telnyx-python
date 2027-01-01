# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .._models import BaseModel
from .meeting_bot_login_group import MeetingBotLoginGroup

__all__ = ["MeetingBotLoginGroupResponse"]


class MeetingBotLoginGroupResponse(BaseModel):
    data: MeetingBotLoginGroup
