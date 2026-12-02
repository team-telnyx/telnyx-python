# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["IamDecision"]


class IamDecision(BaseModel):
    action: str
    """The action decided."""

    allowed_role_ids: List[str]
    """The roles with an allow statement for the action."""

    decision: Literal["allow", "deny", "not_iam_managed"]
    """
    `allow` or `deny`, or `not_iam_managed` when IAM does not decide the request:
    the organization has not enabled IAM, or the principal is the organization
    owner.
    """

    denied_role_ids: List[str]
    """The roles with a deny statement for the action.

    A deny wins, so both lists are filled when roles conflict.
    """

    detail: str
    """The reason, in words."""

    reason: str
    """Why, as a code.

    `action_allowed` when the action is allowed, `action_denied` when a role denies
    it, and `action_not_granted` when no role allows it. `guardrail_denied` when a
    statement of the organization's guardrail denies it, and `guardrail_not_allowed`
    when the guardrail has statements and none allows it. The guardrail applies to
    the organization owner too. `iam_disabled` when the organization has not enabled
    IAM, and `organization_owner` when the principal is the organization owner, who
    holds no roles.
    """

    record_type: Literal["iam_decision"]
    """Identifies the type of the resource."""
