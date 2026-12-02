# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["StatementUpdateParams"]


class StatementUpdateParams(TypedDict, total=False):
    role_id: Required[str]

    actions: Required[SequenceNotStr[str]]
    """
    Exact action IDs from `GET /v2/iam/actions`, wildcards such as `number_order.*`,
    which covers every action ID that starts with `number_order.`, or `*`, which
    covers every action. Every entry must match the catalog. Duplicates are removed.
    """

    effect: Required[Literal["allow", "deny"]]
    """Whether the statement allows or denies its actions."""

    conditions: "IamRoleStatementConditionsParam"
    """Optional conditions. Leaving them out clears the statement's conditions."""


from .iam_role_statement_conditions_param import IamRoleStatementConditionsParam
