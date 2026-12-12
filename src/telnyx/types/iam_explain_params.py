# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["IamExplainParams"]


class IamExplainParams(TypedDict, total=False):
    action: Required[str]
    """An exact action ID from the catalog. A wildcard is refused."""

    auth_method: Required[Literal["v2_api_key", "oauth2", "service_account_token", "workload_identity_token"]]
    """Authentication method of the hypothetical request.

    Actual API-key scopes are not evaluated.
    """

    principal_id: Required[str]
    """The ID of the user or service account to decide for."""

    principal_type: Required[Literal["user", "service_account"]]
    """Whether the principal is a user or a service account."""

    ip: Optional[str]
    """The client IPv4 or IPv6 address to decide for, without a CIDR prefix.

    Without it, a matching statement with an IP condition counts as a deny.
    """
