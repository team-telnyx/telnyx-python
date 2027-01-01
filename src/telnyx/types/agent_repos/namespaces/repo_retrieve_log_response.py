# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoRetrieveLogResponse", "RepoRetrieveLogResponseData"]


class RepoRetrieveLogResponseData(BaseModel):
    author_email: Optional[str] = None

    author_name: Optional[str] = None

    authored_at: Optional[datetime] = None

    committed_at: Optional[datetime] = None

    committer_email: Optional[str] = None

    committer_name: Optional[str] = None

    hash: Optional[str] = None
    """the 40 hex hash of the commit"""

    message: Optional[str] = None

    parents: Optional[List[str]] = None
    """the hashes of the commit's parents, first parent first"""


class RepoRetrieveLogResponse(Envelope):
    data: Optional[List[RepoRetrieveLogResponseData]] = None  # type: ignore
