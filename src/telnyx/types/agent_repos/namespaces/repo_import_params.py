# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RepoImportParams"]


class RepoImportParams(TypedDict, total=False):
    namespace: Required[str]

    branch: str
    """the branch to import; the default when absent"""

    depth: int
    """accepted for compatibility; the full history is imported whatever the value.

    Truncated (shallow) imports are not supported yet.
    """

    github: str
    """
    a GitHub repository as owner/name, imported from
    https://github.com/owner/name.git. A body names exactly one of url and github.
    """

    read_only: bool

    url: str
    """the git source to import; the service refuses URLs it does not allow.

    A body names exactly one of url and github.
    """
