# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["GrantListParams"]


class GrantListParams(TypedDict, total=False):
    filter_principal_id: Annotated[str, PropertyInfo(alias="filter[principal_id]")]
    """Keeps the grants to this user or service account."""

    filter_principal_type: Annotated[
        Literal["user", "service_account", "group"], PropertyInfo(alias="filter[principal_type]")
    ]
    """Keep grants for this principal type: `user`, `service_account`, or `group`."""

    filter_role_id: Annotated[str, PropertyInfo(alias="filter[role_id]")]
    """Keeps the grants of this role."""

    page_number: Annotated[int, PropertyInfo(alias="page[number]")]
    """The page to return, counting from 1."""

    page_size: Annotated[int, PropertyInfo(alias="page[size]")]
    """The number of results per page."""
