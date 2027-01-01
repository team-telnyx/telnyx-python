# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["RepoCreateParams"]


class RepoCreateParams(TypedDict, total=False):
    name: Required[str]
    """
    2 to 63 characters of letters, digits, '.', '\\__' and '-', starting with a letter
    or digit
    """

    default_branch: str
    """named without its refs/heads/ prefix"""

    description: str

    read_only: bool
