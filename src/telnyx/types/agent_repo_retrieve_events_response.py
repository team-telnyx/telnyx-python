# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime

from .._models import BaseModel
from .envelope import Envelope
from .ai.assistants.tests.test_suites.meta import Meta

__all__ = ["AgentRepoRetrieveEventsResponse", "AgentRepoRetrieveEventsResponseData"]


class AgentRepoRetrieveEventsResponseData(BaseModel):
    id: Optional[str] = None
    """The event id, for example evt_test0000000000000000000000."""

    namespace: Optional[str] = None
    """The namespace the event is about."""

    occurred_at: Optional[datetime] = None
    """When the event happened."""

    payload: Optional[Dict[str, object]] = None
    """Type-specific details of the event."""

    repo: Optional[str] = None
    """The repository the event is about."""

    type: Optional[str] = None
    """What happened, for example repo.pushed."""


class AgentRepoRetrieveEventsResponse(Envelope):
    data: Optional[List[AgentRepoRetrieveEventsResponseData]] = None  # type: ignore

    meta: Optional[Meta] = None  # type: ignore
