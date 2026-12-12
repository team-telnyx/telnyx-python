# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, TypedDict

__all__ = ["IamGuardrailStatementConditionsParam"]


class IamGuardrailStatementConditionsParam(TypedDict, total=False, extra_items=object):  # type: ignore[call-arg]
    auth_methods: Optional[List[Literal["v2_api_key"]]]
    """Methods matching the statement.

    Null or omission means unconditional; unknown condition fields are ignored.
    """
