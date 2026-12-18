# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RepoRetrieveLogParams"]


class RepoRetrieveLogParams(TypedDict, total=False):
    namespace: Required[str]

    limit: int
    """how many commits to return, from 1 to 1000"""

    offset: int
    """how many commits of the chain to skip before the first entry"""

    ref: str
    """
    the ref to walk: empty or HEAD is the default branch head, a branch name, a tag
    name, or a 40 hex hash
    """
