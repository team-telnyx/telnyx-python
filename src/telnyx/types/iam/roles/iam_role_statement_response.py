# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .iam_role_statement import IamRoleStatement

__all__ = ["IamRoleStatementResponse"]


class IamRoleStatementResponse(BaseModel):
    data: IamRoleStatement
