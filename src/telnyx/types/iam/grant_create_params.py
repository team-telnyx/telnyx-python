# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["GrantCreateParams"]


class GrantCreateParams(TypedDict, total=False):
    principal_id: Required[str]
    """
    The ID of the user, service account, or Mission Control organization group (UUID
    from `GET /v2/organizations/groups`), in lower case as the API returns it.
    """

    principal_type: Required[Literal["user", "service_account", "group"]]
    """Whether the principal is a user, a service account, or a group."""

    role_id: Required[str]
    """The role to grant, one of the organization's roles."""
