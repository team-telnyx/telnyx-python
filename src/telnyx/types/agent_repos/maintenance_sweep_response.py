# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

from ..._models import BaseModel
from ..envelope import Envelope

__all__ = ["MaintenanceSweepResponse", "MaintenanceSweepResponseData"]


class MaintenanceSweepResponseData(BaseModel):
    candidates: Optional[int] = None
    """How many object files no manifest names."""

    deleted: Optional[int] = None
    """How many candidate object files were old enough to be removed."""

    referenced: Optional[int] = None
    """How many object files some manifest of the organization names."""


class MaintenanceSweepResponse(Envelope):
    data: Optional[MaintenanceSweepResponseData] = None  # type: ignore
