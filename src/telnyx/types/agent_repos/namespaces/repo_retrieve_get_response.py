# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = [
    "RepoRetrieveGetResponse",
    "RepoRetrieveGetResponseData",
    "RepoRetrieveGetResponseDataAuthor",
    "RepoRetrieveGetResponseDataCommitter",
]


class RepoRetrieveGetResponseDataAuthor(BaseModel):
    date: Optional[datetime] = None
    """when the change was authored, with the offset the commit carries"""

    email: Optional[str] = None

    name: Optional[str] = None


class RepoRetrieveGetResponseDataCommitter(BaseModel):
    date: Optional[datetime] = None
    """when the commit was committed, with the offset the commit carries"""

    email: Optional[str] = None

    name: Optional[str] = None


class RepoRetrieveGetResponseData(BaseModel):
    author: Optional[RepoRetrieveGetResponseDataAuthor] = None

    committer: Optional[RepoRetrieveGetResponseDataCommitter] = None

    hash: Optional[str] = None
    """the 40 hex hash of the commit"""

    message: Optional[str] = None

    parents: Optional[List[str]] = None
    """the hashes of the commit's parents, first parent first"""

    tree: Optional[str] = None
    """the 40 hex hash of the commit's root tree"""


class RepoRetrieveGetResponse(Envelope):
    data: Optional[RepoRetrieveGetResponseData] = None  # type: ignore
