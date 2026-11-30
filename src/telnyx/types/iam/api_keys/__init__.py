# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .scope_list_params import ScopeListParams as ScopeListParams
from .scope_create_params import ScopeCreateParams as ScopeCreateParams
from .scope_update_params import ScopeUpdateParams as ScopeUpdateParams

if TYPE_CHECKING:
    from .iam_api_key_scope import IamAPIKeyScope as IamAPIKeyScope
    from .iam_api_key_scope_response import IamAPIKeyScopeResponse as IamAPIKeyScopeResponse


def __getattr__(name: str) -> Any:
    if name == "IamAPIKeyScope":
        from .iam_api_key_scope import IamAPIKeyScope

        return IamAPIKeyScope
    if name == "IamAPIKeyScopeResponse":
        from .iam_api_key_scope_response import IamAPIKeyScopeResponse

        return IamAPIKeyScopeResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
