# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .iam_role import IamRole
from ..._models import BaseModel

__all__ = ["IamRoleResponse"]


class IamRoleResponse(BaseModel):
    data: IamRole
