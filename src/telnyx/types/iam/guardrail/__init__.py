# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .statement_list_params import StatementListParams as StatementListParams
from .statement_create_params import StatementCreateParams as StatementCreateParams
from .statement_update_params import StatementUpdateParams as StatementUpdateParams
from .iam_guardrail_statement_conditions_param import (
    IamGuardrailStatementConditionsParam as IamGuardrailStatementConditionsParam,
)

if TYPE_CHECKING:
    from .iam_guardrail_statement import IamGuardrailStatement as IamGuardrailStatement
    from .iam_guardrail_statement_response import IamGuardrailStatementResponse as IamGuardrailStatementResponse
    from .iam_guardrail_statement_conditions import IamGuardrailStatementConditions as IamGuardrailStatementConditions


def __getattr__(name: str) -> Any:
    if name == "IamGuardrailStatement":
        from .iam_guardrail_statement import IamGuardrailStatement

        return IamGuardrailStatement
    if name == "IamGuardrailStatementConditions":
        from .iam_guardrail_statement_conditions import IamGuardrailStatementConditions

        return IamGuardrailStatementConditions
    if name == "IamGuardrailStatementResponse":
        from .iam_guardrail_statement_response import IamGuardrailStatementResponse

        return IamGuardrailStatementResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
