# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["IamV2APIKeyRulesParam"]


class IamV2APIKeyRulesParam(TypedDict, total=False):
    max_lifetime_days: Optional[int]
    """Maximum lifetime in days from creation.

    Null clears the cap; omission preserves it. Requires an explicit expires_at when
    enforced.
    """

    require_scope: bool
    """
    Require an explicit scope when using an API key, including on IAM-exempt
    requests.
    """
