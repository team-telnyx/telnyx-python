# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["SqldbCreateParams"]


class SqldbCreateParams(TypedDict, total=False):
    name: Required[str]
    """Database name.

    Lowercase letters, numbers, and hyphens only; must start and end with a letter
    or number.
    """

    region: str
    """Region to host the database in, for example `us-east-2` or `eu-west-1`.

    The region is fixed at creation and cannot be changed later. Omitted values
    place the database in the platform's default region; regional responses expose
    the value as `region`.
    """
