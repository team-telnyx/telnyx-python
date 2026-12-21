# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["RepoRetrieveTokensParams"]


class RepoRetrieveTokensParams(TypedDict, total=False):
    namespace: Required[str]

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """The 1-based page number to answer; the default is 1.

    page is also accepted as the plain spelling page.
    """

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The page size, an integer from 1 to 100; the default is 30.

    per_page is also accepted as the plain spelling.
    """

    state: Literal["active", "expired", "revoked", "all"]
    """
    Which tokens to list: active (the default), expired, revoked or all, judged at
    the time of the request.
    """
