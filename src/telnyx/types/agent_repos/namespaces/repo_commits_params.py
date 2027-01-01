# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["RepoCommitsParams", "Author", "Change"]


class RepoCommitsParams(TypedDict, total=False):
    namespace: Required[str]

    author: Required[Author]
    """the identity the commit names as its author and committer"""

    branch: Required[str]
    """the branch to commit on; created when it does not exist"""

    changes: Required[Iterable[Change]]

    message: Required[str]
    """the commit message; required"""

    expected_head: str
    """
    when set, the commit is written only when the branch is at this hash; a stale
    value is 409
    """


class Author(TypedDict, total=False):
    """the identity the commit names as its author and committer"""

    email: Required[str]

    name: Required[str]


class Change(TypedDict, total=False):
    path: Required[str]
    """file path inside the repository"""

    content_base64: str
    """new file content, standard base64 with padding; ignored when delete is true"""

    delete: bool
    """true to delete the file"""

    executable: bool
    """true to set the executable bit on the file"""
