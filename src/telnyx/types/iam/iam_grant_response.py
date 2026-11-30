# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .iam_grant import IamGrant

__all__ = ["IamGrantResponse"]


class IamGrantResponse(BaseModel):
    data: IamGrant
