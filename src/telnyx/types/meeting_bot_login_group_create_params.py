# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["MeetingBotLoginGroupCreateParams"]


class MeetingBotLoginGroupCreateParams(TypedDict, total=False):
    name: Required[str]
    """Letters, digits, spaces, and underscores, with at least one letter or digit.

    Unique per platform within the account.
    """

    platform: Required[Literal["google_meet", "teams"]]
