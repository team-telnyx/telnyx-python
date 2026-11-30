# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .iam_api_key_scope import IamAPIKeyScope

__all__ = ["IamAPIKeyScopeResponse"]


class IamAPIKeyScopeResponse(BaseModel):
    data: IamAPIKeyScope
