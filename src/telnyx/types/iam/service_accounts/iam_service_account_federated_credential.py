# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from datetime import datetime
from typing_extensions import Literal

from ...._models import BaseModel
from .iam_service_account_federated_credential_github_params import IamServiceAccountFederatedCredentialGitHubParams

__all__ = ["IamServiceAccountFederatedCredential"]


class IamServiceAccountFederatedCredential(BaseModel):
    id: str
    """The federated credential's ID."""

    created_at: datetime
    """When the federated credential was added."""

    params: IamServiceAccountFederatedCredentialGitHubParams
    """The GitHub Actions workflow runs a federated credential of type `github` names."""

    record_type: Literal["service_account_federated_credential"]
    """Identifies the type of the resource."""

    service_account_id: str
    """The ID of the service account the workloads act as."""

    type: Literal["github"]
    """The platform that signs the workloads' tokens."""

    updated_at: datetime
    """When the federated credential last changed."""
