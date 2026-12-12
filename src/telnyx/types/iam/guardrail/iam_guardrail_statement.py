# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel
from .iam_guardrail_statement_conditions import IamGuardrailStatementConditions

__all__ = ["IamGuardrailStatement"]


class IamGuardrailStatement(BaseModel):
    id: str
    """The guardrail statement's ID."""

    actions: List[str]
    """Action IDs, wildcards such as `number.*`, or `*`."""

    conditions: IamGuardrailStatementConditions

    created_at: datetime
    """When the statement was created."""

    effect: Literal["allow", "deny"]
    """Whether the statement allows or denies its actions."""

    organization_id: str
    """The organization the guardrail belongs to."""

    record_type: Literal["iam_guardrail_statement"]
    """Identifies the type of the resource."""

    updated_at: datetime
    """When the statement was last changed."""
