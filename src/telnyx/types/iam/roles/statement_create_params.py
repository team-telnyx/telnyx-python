# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["StatementCreateParams"]


class StatementCreateParams(TypedDict, total=False):
    actions: Required[SequenceNotStr[str]]
    """
    Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
    which covers every action ID that starts with `number_order.`, or `*`, which
    covers every action. Every entry must match the catalog. Duplicates are removed.
    """

    conditions: "IamRoleStatementConditionsParam"
    """Optional conditions. Without them, the statement applies to every request."""

    effect: Literal["allow", "deny"]
    """Whether the statement allows or denies its actions."""


from .iam_role_statement_conditions_param import IamRoleStatementConditionsParam
