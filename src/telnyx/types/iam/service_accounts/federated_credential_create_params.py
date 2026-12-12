# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["FederatedCredentialCreateParams"]


class FederatedCredentialCreateParams(TypedDict, total=False):
    params: Required["IamServiceAccountFederatedCredentialGitHubParamsParam"]
    """The GitHub Actions workflow runs a federated credential of type `github` names."""

    type: Required[Literal["github"]]
    """The platform that signs the workloads' tokens."""


from .iam_service_account_federated_credential_github_params_param import (
    IamServiceAccountFederatedCredentialGitHubParamsParam,
)
