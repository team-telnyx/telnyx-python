# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel

__all__ = ["IamV2APIKeyRules"]


class IamV2APIKeyRules(BaseModel):
    max_lifetime_days: Optional[int] = None
    """Maximum lifetime in days from creation.

    Null clears the cap; omission preserves it. Requires an explicit expires_at when
    enforced.
    """

    require_scope: Optional[bool] = None
    """
    Require an explicit scope when using an API key, including on IAM-exempt
    requests.
    """
