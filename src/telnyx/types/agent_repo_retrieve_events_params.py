# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AgentRepoRetrieveEventsParams"]


class AgentRepoRetrieveEventsParams(TypedDict, total=False):
    cursor: str
    """The next_cursor of the previous answer, to read the next page."""

    limit: int
    """How many events to return, from 1 to 200. Defaults to 50."""
