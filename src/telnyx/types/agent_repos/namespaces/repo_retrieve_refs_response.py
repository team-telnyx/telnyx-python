# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal

from ...._models import BaseModel
from ...envelope import Envelope
from ...ai.assistants.tests.test_suites.meta import Meta

__all__ = ["RepoRetrieveRefsResponse", "RepoRetrieveRefsResponseData"]


class RepoRetrieveRefsResponseData(BaseModel):
    hash: str
    """
    40-character lowercase hex commit hash; empty for a symbolic ref other than HEAD
    """

    name: str
    """full ref name, for example refs/heads/main or HEAD"""

    target: str
    """
    ref name HEAD points at when HEAD is symbolic, for example refs/heads/main;
    empty otherwise
    """

    type: Literal["branch", "tag", "other", "head"]
    """
    branch for refs/heads/_, tag for refs/tags/_, head for the leading HEAD item,
    other otherwise
    """


class RepoRetrieveRefsResponse(Envelope):
    data: Optional[List[RepoRetrieveRefsResponseData]] = None  # type: ignore

    meta: Optional[Meta] = None  # type: ignore
