# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .iam_action import IamAction

__all__ = ["ActionRetrieveResponse"]


class ActionRetrieveResponse(BaseModel):
    data: IamAction
