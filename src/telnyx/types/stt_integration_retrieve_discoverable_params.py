# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["SttIntegrationRetrieveDiscoverableParams", "Page"]


class SttIntegrationRetrieveDiscoverableParams(TypedDict, total=False):
    page: Page
    """Consolidated page parameter (deepObject style).

    Originally: page[size], page[number]
    """

    status: "CommunitySttEngineStatus"
    """Filter by status."""

    visibility: "CommunitySttEngineVisibility"
    """Filter by visibility."""


class Page(TypedDict, total=False):
    """Consolidated page parameter (deepObject style).

    Originally: page[size], page[number]
    """

    number: int

    size: int
    """Clamped to 1-100."""


from .community_stt_engine_status import CommunitySttEngineStatus
from .community_stt_engine_visibility import CommunitySttEngineVisibility
