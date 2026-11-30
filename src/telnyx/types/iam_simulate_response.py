# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List

from .._models import BaseModel
from .iam_decision import IamDecision

__all__ = ["IamSimulateResponse"]


class IamSimulateResponse(BaseModel):
    data: List[IamDecision]
    """One decision per request, in the order of the requests."""
