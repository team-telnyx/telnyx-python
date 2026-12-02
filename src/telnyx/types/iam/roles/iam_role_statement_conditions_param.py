# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from ...._types import SequenceNotStr

__all__ = ["IamRoleStatementConditionsParam"]


class IamRoleStatementConditionsParam(TypedDict, total=False):
    """Conditions a request must meet for the statement to apply to it."""

    ip: Optional[SequenceNotStr[str]]
    """IPv4 or IPv6 addresses or CIDR ranges, such as `203.0.113.0/24`.

    The statement applies only to requests from one of them. A bare address is a
    single host. `null` means no IP condition.
    """
