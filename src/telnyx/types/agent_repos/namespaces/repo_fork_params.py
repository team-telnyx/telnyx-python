# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["RepoForkParams"]


class RepoForkParams(TypedDict, total=False):
    namespace: Required[str]

    body_name: Required[Annotated[str, PropertyInfo(alias="name")]]
    """
    name of the fork: 2 to 63 characters of letters, digits, '.', '\\__' and '-',
    starting with a letter or digit
    """

    default_branch_only: bool
    """
    with true the fork carries only HEAD and the default branch's ref, not every ref
    of the parent
    """

    description: str

    read_only: bool
