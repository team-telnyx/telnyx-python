# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .token_list_params import TokenListParams as TokenListParams
from .token_create_params import TokenCreateParams as TokenCreateParams
from .token_update_params import TokenUpdateParams as TokenUpdateParams
from .federated_credential_list_params import FederatedCredentialListParams as FederatedCredentialListParams
from .federated_credential_create_params import FederatedCredentialCreateParams as FederatedCredentialCreateParams
from .iam_service_account_federated_credential_github_params_param import (
    IamServiceAccountFederatedCredentialGitHubParamsParam as IamServiceAccountFederatedCredentialGitHubParamsParam,
)

if TYPE_CHECKING:
    from .token_create_response import TokenCreateResponse as TokenCreateResponse
    from .iam_service_account_token import IamServiceAccountToken as IamServiceAccountToken
    from .iam_service_account_token_response import IamServiceAccountTokenResponse as IamServiceAccountTokenResponse
    from .iam_service_account_federated_credential import (
        IamServiceAccountFederatedCredential as IamServiceAccountFederatedCredential,
    )
    from .iam_service_account_federated_credential_response import (
        IamServiceAccountFederatedCredentialResponse as IamServiceAccountFederatedCredentialResponse,
    )
    from .iam_service_account_federated_credential_github_params import (
        IamServiceAccountFederatedCredentialGitHubParams as IamServiceAccountFederatedCredentialGitHubParams,
    )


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
    if name == "IamServiceAccountFederatedCredential":
        from .iam_service_account_federated_credential import IamServiceAccountFederatedCredential

        return IamServiceAccountFederatedCredential
    if name == "IamServiceAccountFederatedCredentialGitHubParams":
        from .iam_service_account_federated_credential_github_params import (
            IamServiceAccountFederatedCredentialGitHubParams,
        )

        return IamServiceAccountFederatedCredentialGitHubParams
    if name == "IamServiceAccountFederatedCredentialResponse":
        from .iam_service_account_federated_credential_response import IamServiceAccountFederatedCredentialResponse

        return IamServiceAccountFederatedCredentialResponse
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
