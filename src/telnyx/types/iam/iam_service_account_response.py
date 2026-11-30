# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ..._models import BaseModel
from .iam_service_account import IamServiceAccount

__all__ = ["IamServiceAccountResponse"]


class IamServiceAccountResponse(BaseModel):
    data: IamServiceAccount
