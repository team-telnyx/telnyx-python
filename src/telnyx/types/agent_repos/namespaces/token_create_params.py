# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["TokenCreateParams"]


class TokenCreateParams(TypedDict, total=False):
    repo: Required[str]
    """The name of the repository the token may act on."""

    scope: Literal["read", "write"]
    """What the token lets a git client do; read or write. The default is write."""

    ttl: int
    """The lifetime of the token, in seconds; between 60 and one year.

    The default is 86400, one day.
    """
