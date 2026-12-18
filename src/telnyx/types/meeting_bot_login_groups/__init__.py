# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .login_create_params import LoginCreateParams as LoginCreateParams

if TYPE_CHECKING:
    from .meeting_bot_login import MeetingBotLogin as MeetingBotLogin
    from .login_create_response import LoginCreateResponse as LoginCreateResponse


def __getattr__(name: str) -> Any:
    if name == "MeetingBotLogin":
        from .meeting_bot_login import MeetingBotLogin

        return MeetingBotLogin
    if name == "LoginCreateResponse":
        from .login_create_response import LoginCreateResponse

        return LoginCreateResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
