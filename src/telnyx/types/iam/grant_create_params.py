# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["GrantCreateParams"]


class GrantCreateParams(TypedDict, total=False):
    principal_id: Required[str]
    """
    The ID of a user of the organization other than the owner, as the Organization
    Users API returns it, or the ID of a service account of the organization. Send
    it in lower case, as the API returns it.
    """

    principal_type: Required[Literal["user", "service_account"]]
    """Whether the principal is a user or a service account."""

    role_id: Required[str]
    """The role to grant, one of the organization's roles."""
