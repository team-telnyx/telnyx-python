# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from ...._models import BaseModel
from .iam_guardrail_statement import IamGuardrailStatement

__all__ = ["IamGuardrailStatementResponse"]


class IamGuardrailStatementResponse(BaseModel):
    data: IamGuardrailStatement
