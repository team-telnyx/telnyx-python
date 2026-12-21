# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoImportResponse", "RepoImportResponseData"]


class RepoImportResponseData(BaseModel):
    id: str
    """the repository's stable identifier, fixed when the repository is created"""

    token: str
    """write token plaintext, shown once"""

    created_at: datetime

    default_branch: str
    """named without its refs/heads/ prefix"""

    description: Optional[str] = None
    """the repository's description, null when it has none"""

    last_push_at: Optional[datetime] = None
    """
    time of the last change to the repository's refs, by a push or by an import,
    null before the first one
    """

    name: str

    namespace: str

    read_only: bool

    remote: str
    """the URL a git client clones and pushes to"""

    source: Optional[str] = None
    """
    namespace/name of the repository this was forked from, the URL of the git source
    this was imported from, null otherwise
    """

    status: str
    """\"importing" while the background import runs, "ready" otherwise"""

    token_expires_at: datetime
    """time the token stops working, in UTC, to the second"""

    updated_at: datetime


class RepoImportResponse(Envelope):
    data: Optional[RepoImportResponseData] = None  # type: ignore
