# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["IamRetrieveAccessLogsResponse", "Data", "Metadata", "MetadataCursors"]


class Data(BaseModel):
    id: str
    """The entry's ID."""

    action: Optional[str] = None
    """The action the request's route declares."""

    allowed_role_ids: List[str]
    """The granted roles with an allow statement for the action."""

    cred_id: str
    """The ID of the credential the request used."""

    cred_type: str
    """
    The kind of credential the request used: `apikey`, `tmptok` for a Mission
    Control Portal session, `oauth2`, `sat` for a service account token, or `wit`
    for the token of a workload a service account trusts.
    """

    decision: Literal["allow", "deny"]
    """Whether the request was allowed or refused."""

    decision_reason: str
    """
    Why, as a code, such as `action_allowed`, `action_denied`, `action_not_granted`,
    `credential_scope_required`, `credential_scope_denied`,
    `credential_scope_not_allowed`, `guardrail_denied`, or `guardrail_not_allowed`.
    """

    denied_role_ids: List[str]
    """The granted roles with a deny statement for the action."""

    ip_ingress: Optional[str] = None
    """The client address Telnyx saw."""

    method: str
    """The HTTP method of the request."""

    path: str
    """The path of the request."""

    record_type: Literal["iam_access_log"]
    """Identifies the type of the resource."""

    request_id: Optional[str] = None
    """The request's `x-request-id`."""

    service_account_id: Optional[str] = None
    """The service account that sent the request, if any."""

    timestamp: datetime
    """When the request was decided."""

    user_id: str
    """The user who sent the request.

    For a request with a service account token, or one sent into a managed
    organization, this is an organization's ID.
    """


class MetadataCursors(BaseModel):
    after: Optional[str] = None
    """Pass it as `page[after]` to get the next page.

    `null` when the page holds fewer entries than `page[size]`.
    """


class Metadata(BaseModel):
    cursors: MetadataCursors


class IamRetrieveAccessLogsResponse(BaseModel):
    data: List[Data]

    metadata: Metadata
