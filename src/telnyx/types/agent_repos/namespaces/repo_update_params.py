# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RepoUpdateParams"]


class RepoUpdateParams(TypedDict, total=False):
    namespace: Required[str]

    default_branch: str
    """a valid branch name, without its refs/heads/ prefix; does not move HEAD"""

    description: str
    """at most 500 characters; an empty string clears it"""

    read_only: bool
    """a present false lifts the flag"""
