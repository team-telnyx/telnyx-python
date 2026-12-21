# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ....._utils import PropertyInfo

__all__ = ["BranchCreateParams"]


class BranchCreateParams(TypedDict, total=False):
    namespace: Required[str]

    body_name: Required[Annotated[str, PropertyInfo(alias="name")]]
    """
    the new branch's name, without the refs/heads/ prefix; no empty name, no "..",
    no space or ~^:?\\**[, no backslash, no leading or trailing slash, no .lock suffix
    """

    from_: Annotated[str, PropertyInfo(alias="from")]
    """
    a ref or 40-character hex hash the branch starts at; empty or omitted means HEAD
    """
