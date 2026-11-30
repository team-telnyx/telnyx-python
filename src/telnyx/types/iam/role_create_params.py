# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["RoleCreateParams"]


class RoleCreateParams(TypedDict, total=False):
    name: Required[str]
    """The role's name, unique in the organization without regard to case."""

    description: Optional[str]
    """What the role is for."""
