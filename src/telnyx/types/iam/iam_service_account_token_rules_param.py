# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["IamServiceAccountTokenRulesParam"]


class IamServiceAccountTokenRulesParam(TypedDict, total=False):
    max_lifetime_days: Optional[int]
    """Maximum lifetime in days from creation.

    Null clears the cap; omission preserves it. Requires an explicit expires_at when
    enforced.
    """
