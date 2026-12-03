# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .statement_list_params import StatementListParams as StatementListParams
from .statement_create_params import StatementCreateParams as StatementCreateParams
from .statement_update_params import StatementUpdateParams as StatementUpdateParams
from .iam_role_statement_conditions_param import IamRoleStatementConditionsParam as IamRoleStatementConditionsParam

if TYPE_CHECKING:
    from .iam_role_statement import IamRoleStatement as IamRoleStatement
    from .iam_role_statement_response import IamRoleStatementResponse as IamRoleStatementResponse
    from .iam_role_statement_conditions import IamRoleStatementConditions as IamRoleStatementConditions


def __getattr__(name: str) -> Any:
    if name == "IamRoleStatement":
        from .iam_role_statement import IamRoleStatement

        return IamRoleStatement
    if name == "IamRoleStatementConditions":
        from .iam_role_statement_conditions import IamRoleStatementConditions

        return IamRoleStatementConditions
    if name == "IamRoleStatementResponse":
        from .iam_role_statement_response import IamRoleStatementResponse

        return IamRoleStatementResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
