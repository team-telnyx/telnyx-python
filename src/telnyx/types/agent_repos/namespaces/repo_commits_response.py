# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ...._models import BaseModel
from ...envelope import Envelope

__all__ = ["RepoCommitsResponse", "RepoCommitsResponseData"]


class RepoCommitsResponseData(BaseModel):
    branch: str
    """the branch the commit went on, as the body named it"""

    hash: str
    """40-character lowercase hex hash of the new commit"""

    parent: str
    """
    40-character lowercase hex hash of the parent commit; empty when the branch did
    not exist and was created
    """


class RepoCommitsResponse(Envelope):
    data: Optional[RepoCommitsResponseData] = None  # type: ignore
