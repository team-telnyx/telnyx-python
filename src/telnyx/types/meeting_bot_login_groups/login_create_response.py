# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .meeting_bot_login import MeetingBotLogin

__all__ = ["LoginCreateResponse"]


class LoginCreateResponse(BaseModel):
    data: MeetingBotLogin
    """One bot account in a login group.

    Passwords, certificates, and private keys are never returned.
    """
