# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .._models import BaseModel

__all__ = ["IntRange"]


class IntRange(BaseModel):
    """A whole-number resource per GPU."""

    default: int
    """Per GPU: what a sandbox of this type gets, multiplied by its GPU count."""

    max: int
    """Equal to `default`."""
