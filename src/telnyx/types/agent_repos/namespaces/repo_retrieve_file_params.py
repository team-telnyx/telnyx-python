# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RepoRetrieveFileParams"]


class RepoRetrieveFileParams(TypedDict, total=False):
    namespace: Required[str]

    path: Required[str]
    """the path of the file in the commit's tree"""

    ref: str
    """
    the ref to read at: empty or HEAD is the default branch head, a branch name, a
    tag name, or a 40 hex hash
    """
