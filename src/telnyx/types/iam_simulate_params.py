# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["IamSimulateParams", "Request"]


class IamSimulateParams(TypedDict, total=False):
    principal_id: Required[str]
    """The ID of the user or service account to decide for."""

    principal_type: Required[Literal["user", "service_account"]]
    """Whether the principal is a user or a service account."""

    requests: Required[Iterable[Request]]
    """The requests to decide."""

    with_role_ids: Required[SequenceNotStr[str]]
    """The roles of the organization to decide with, in place of the principal's
    grants.

    Duplicates are removed.
    """


class Request(TypedDict, total=False):
    action: Required[str]
    """An exact action ID from the catalog. A wildcard is refused."""

    auth_method: Required[Literal["v2_api_key", "oauth2", "service_account_token", "workload_identity_token"]]
    """Authentication method of the hypothetical request.

    Actual API-key scopes are not evaluated.
    """

    ip: Optional[str]
    """The client IPv4 or IPv6 address to decide for, without a CIDR prefix.

    Without it, a matching statement with an IP condition counts as a deny.
    """
