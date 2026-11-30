# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .iam_service_account_token import IamServiceAccountToken

__all__ = ["IamServiceAccountTokenResponse"]


class IamServiceAccountTokenResponse(BaseModel):
    data: IamServiceAccountToken
