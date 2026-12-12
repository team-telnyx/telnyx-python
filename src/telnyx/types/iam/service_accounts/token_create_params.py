# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["TokenCreateParams"]


class TokenCreateParams(TypedDict, total=False):
    name: Required[str]
    """The token's name, unique among the service account's tokens."""

    expires_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """When the token expires, in the future.

    Leave it out for a token that never expires. When IAM lifetime enforcement
    applies, creation requires an explicit expiry within
    service_account_token_rules.max_lifetime_days from creation. Existing tokens are
    not rewritten.
    """

    tags: SequenceNotStr[str]
    """Up to 10 labels for grouping and filtering tokens, each up to 150 characters."""
