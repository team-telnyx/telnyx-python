# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .token_list_params import TokenListParams as TokenListParams
from .token_create_params import TokenCreateParams as TokenCreateParams
from .token_update_params import TokenUpdateParams as TokenUpdateParams

if TYPE_CHECKING:
    from .token_create_response import TokenCreateResponse as TokenCreateResponse
    from .iam_service_account_token import IamServiceAccountToken as IamServiceAccountToken
    from .iam_service_account_token_response import IamServiceAccountTokenResponse as IamServiceAccountTokenResponse


def __getattr__(name: str) -> Any:
    if name == "IamServiceAccountToken":
        from .iam_service_account_token import IamServiceAccountToken

        return IamServiceAccountToken
    if name == "IamServiceAccountTokenResponse":
        from .iam_service_account_token_response import IamServiceAccountTokenResponse

        return IamServiceAccountTokenResponse
    if name == "TokenCreateResponse":
        from .token_create_response import TokenCreateResponse

        return TokenCreateResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
