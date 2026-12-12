# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel

__all__ = ["IamServiceAccountTokenRules"]


class IamServiceAccountTokenRules(BaseModel):
    max_lifetime_days: Optional[int] = None
    """Maximum lifetime in days from creation.

    Null clears the cap; omission preserves it. Requires an explicit expires_at when
    enforced.
    """
