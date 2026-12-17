# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from datetime import datetime

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoForkResponse", "RepoForkResponseData"]


class RepoForkResponseData(BaseModel):
    id: str
    """the repository's stable identifier, fixed when the repository is created"""

    token: str
    """write token plaintext for the fork, shown once"""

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

    objects: int
    """
    the number of Git objects the fork carries, counted from the object files its
    manifest names
    """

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
    """time the fork's token stops working"""

    updated_at: datetime


class RepoForkResponse(Envelope):
    data: Optional[RepoForkResponseData] = None  # type: ignore
