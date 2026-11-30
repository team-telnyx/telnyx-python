# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["TokenUpdateParams"]


class TokenUpdateParams(TypedDict, total=False):
    id: Required[str]

    name: str
    """The token's name, unique among the service account's tokens."""

    tags: SequenceNotStr[str]
    """Up to 10 labels for grouping and filtering tokens, each up to 150 characters."""
