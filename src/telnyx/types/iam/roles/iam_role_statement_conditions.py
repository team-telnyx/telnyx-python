# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from ...._models import BaseModel

__all__ = ["IamRoleStatementConditions"]


class IamRoleStatementConditions(BaseModel):
    """Conditions a request must meet for the statement to apply to it."""

    ip: Optional[List[str]] = None
    """IPv4 or IPv6 addresses or CIDR ranges, such as `203.0.113.0/24`.

    The statement applies only to requests from one of them. A bare address is a
    single host. `null` means no IP condition.
    """
