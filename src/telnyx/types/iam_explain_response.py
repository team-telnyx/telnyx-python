# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .._models import BaseModel
from .iam_decision import IamDecision

__all__ = ["IamExplainResponse"]


class IamExplainResponse(BaseModel):
    data: IamDecision
